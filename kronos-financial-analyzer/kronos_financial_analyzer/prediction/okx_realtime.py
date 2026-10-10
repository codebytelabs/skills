# -*- coding: utf-8 -*-
"""
OKX Real-Time Kronos Prediction Service

Provides:
- Real-time OHLCV data aggregation from OKX WebSocket
- Rolling window data management (configurable context length)
- Kronos model inference with low latency
- REST + WebSocket API for serving predictions
"""

import asyncio
import json
import logging
import os
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from collections import deque
import yaml
import pandas as pd

# Optional imports (depending on setup)
try:
    import ccxt.async_support as ccxt_async
    CCXT_AVAILABLE = True
except ImportError:
    CCXT_AVAILABLE = False

try:
    from fastapi import FastAPI, WebSocket, WebSocketDisconnect
    from fastapi.responses import JSONResponse
    import uvicorn
    FASTAPI_AVAILABLE = True
except ImportError:
    FASTAPI_AVAILABLE = False

# Local imports
from .predictor import load_predictor, PredictionResult
from ...config import Config

logger = logging.getLogger(__name__)


@dataclass
class Candle:
    """OHLCV candle data structure."""
    timestamp: int  # ms
    open: float
    high: float
    low: float
    close: float
    volume: float

    def to_dict(self):
        return asdict(self)


@dataclass
class SymbolConfig:
    """Configuration for a symbol."""
    symbol: str
    interval: str  # e.g., "1h"
    context_days: int = 90
    prediction_horizon: int = 5

    @property
    def max_candles(self) -> int:
        """Approximate number of candles needed for context."""
        # For 1h candles: 24 per day; for 1d: 1 per day
        interval_minutes = self._interval_to_minutes()
        candles_per_day = 24 * 60 / interval_minutes
        return int(self.context_days * candles_per_day) + 50  # buffer

    def _interval_to_minutes(self) -> int:
        """Convert interval string to minutes."""
        unit = self.interval[-1]
        value = int(self.interval[:-1])
        if unit == 'm':
            return value
        elif unit == 'h':
            return value * 60
        elif unit == 'd':
            return value * 1440
        else:
            raise ValueError(f"Unsupported interval: {self.interval}")


class OKXWebSocketClient:
    """OKX WebSocket client for public market data."""

    def __init__(self, ws_url: str = "wss://ws.okx.com:8443/ws/v5/public"):
        self.ws_url = ws_url
        self.ws = None
        self.subscriptions: List[str] = []
        self.running = False
        self.callbacks: List = []

    async def connect(self):
        """Establish WebSocket connection."""
        try:
            import websockets
        except ImportError:
            raise ImportError("websockets is required: pip install websockets")

        self.ws = await websockets.connect(self.ws_url)
        logger.info("Connected to OKX WebSocket")

    async def subscribe(self, channel: str, inst_id: str):
        """Subscribe to a channel for an instrument."""
        sub_msg = {
            "op": "subscribe",
            "args": [
                {
                    "channel": channel,
                    "instId": inst_id
                }
            ]
        }
        await self.ws.send(json.dumps(sub_msg))
        self.subscriptions.append(f"{channel}:{inst_id}")
        logger.info(f"Subscribed to {channel} for {inst_id}")

    async def unsubscribe(self, channel: str, inst_id: str):
        """Unsubscribe from a channel."""
        unsub_msg = {
            "op": "unsubscribe",
            "args": [
                {
                    "channel": channel,
                    "instId": inst_id
                }
            ]
        }
        await self.ws.send(json.dumps(unsub_msg))
        self.subscriptions.remove(f"{channel}:{inst_id}")
        logger.info(f"Unsubscribed from {channel} for {inst_id}")

    async def listen(self, callback):
        """Listen for incoming messages and invoke callback."""
        try:
            async for message in self.ws:
                data = json.loads(message)
                if 'data' in data:
                    await callback(data)
        except Exception as e:
            logger.error(f"WebSocket listen error: {e}")
            raise

    async def close(self):
        """Close WebSocket connection."""
        if self.ws:
            await self.ws.close()
            self.ws = None
            logger.info("WebSocket closed")


class CandleBuffer:
    """Rolling buffer for managing OHLCV data."""

    def __init__(self, symbol: str, interval: str, maxlen: int):
        self.symbol = symbol
        self.interval = interval
        self.buffer: deque = deque(maxlen=maxlen)
        self.last_timestamp: Optional[int] = None

    def add_candle(self, candle: Candle):
        """Add a new candle, handling gaps and duplicates."""
        if self.last_timestamp is not None and candle.timestamp <= self.last_timestamp:
            logger.debug(f"Ignoring duplicate or out-of-order candle for {self.symbol}")
            return

        # Check for gaps (missing candles)
        if self.last_timestamp is not None:
            expected_ts = self.last_timestamp + self._interval_ms()
            if candle.timestamp > expected_ts:
                gap_count = (candle.timestamp - expected_ts) // self._interval_ms()
                logger.warning(f"Gap detected for {self.symbol}: missing ~{gap_count} candles")

        self.buffer.append(candle)
        self.last_timestamp = candle.timestamp

    def _interval_ms(self) -> int:
        """Get interval in milliseconds."""
        interval_str = self.interval
        unit = interval_str[-1]
        value = int(interval_str[:-1])
        if unit == 'm':
            return value * 60 * 1000
        elif unit == 'h':
            return value * 60 * 60 * 1000
        elif unit == 'd':
            return value * 24 * 60 * 60 * 1000
        else:
            raise ValueError(f"Unsupported interval: {interval_str}")

    def to_dataframe(self) -> pd.DataFrame:
        """Convert buffer to pandas DataFrame."""
        if not self.buffer:
            return pd.DataFrame(columns=["open", "high", "low", "close", "volume"])

        data = [c.to_dict() for c in self.buffer]
        df = pd.DataFrame(data)
        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
        df.set_index("timestamp", inplace=True)
        df.rename(columns={
            "open": "open",
            "high": "high",
            "low": "low",
            "close": "close",
            "volume": "volume"
        }, inplace=True)
        return df[["open", "high", "low", "close", "volume"]]

    def is_ready(self, min_points: int) -> bool:
        """Check if buffer has enough data for prediction."""
        return len(self.buffer) >= min_points


class RealtimePredictionService:
    """Main service orchestrating data fetching and prediction."""

    def __init__(
        self,
        config_path: str = "config/okx_api.yml",
        predictions_dir: str = "logs/predictions"
    ):
        self.config = self._load_config(config_path)
        self.predictor: Optional[Any] = None
        self.buffers: Dict[str, CandleBuffer] = {}
        self.ws_client: Optional[OKXWebSocketClient] = None
        self.running = False
        self.predictions: Dict[str, Dict] = {}
        self.predictions_dir = Path(predictions_dir)
        self.predictions_dir.mkdir(parents=True, exist_ok=True)

        # Setup logging
        log_level = getattr(logging, self.config.get('logging', {}).get('level', 'INFO'))
        logging.basicConfig(level=log_level)

    def _load_config(self, path: str) -> dict:
        """Load YAML configuration."""
        config_file = Path(path)
        if not config_file.exists():
            raise FileNotFoundError(f"Config file not found: {path}")

        with open(config_file, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)

        # Override API credentials from environment variables if set
        api_cfg = config.get('api', {})
        env_key = os.getenv('OKX_API_KEY')
        env_secret = os.getenv('OKX_API_SECRET')
        env_passphrase = os.getenv('OKX_API_PASSPHRASE')

        if env_key:
            api_cfg['key'] = env_key
        if env_secret:
            api_cfg['secret'] = env_secret
        if env_passphrase:
            api_cfg['passphrase'] = env_passphrase

        config['api'] = api_cfg
        return config

    async def initialize(self):
        """Initialize predictor and establish data buffers."""
        logger.info("Initializing RealtimePredictionService...")

        # Load predictor
        model_name = self.config['prediction']['model']
        device = self.config['prediction'].get('device', 'cpu')
        logger.info(f"Loading predictor: {model_name} on {device}")
        self.predictor = load_predictor(
            model_type=model_name,
            device=device,
            # Use local weight dir if configured
            weights_path=self.config.get('model', {}).get('weights_path')
        )

        # Initialize buffers for each symbol
        for symbol_cfg in self.config['symbols']:
            symbol = symbol_cfg['symbol']
            interval = symbol_cfg.get('interval', '1h')
            context_days = symbol_cfg.get('context_days', self.config['prediction']['context_days'])

            # Create buffer
            symbol_config = SymbolConfig(
                symbol=symbol,
                interval=interval,
                context_days=context_days
            )
            self.buffers[symbol] = CandleBuffer(
                symbol=symbol,
                interval=interval,
                maxlen=symbol_config.max_candles
            )
            logger.info(f"Buffer initialized for {symbol} ({interval}), max_candles={symbol_config.max_candles}")

        logger.info("Service initialized")

    async def start_websocket(self):
        """Start WebSocket connection and subscriptions."""
        ws_url = self.config['websocket']['public_ws_url']
        self.ws_client = OKXWebSocketClient(ws_url)

        await self.ws_client.connect()

        # Subscribe to all symbols
        for symbol_cfg in self.config['symbols']:
            symbol = symbol_cfg['symbol']
            interval = symbol_cfg.get('interval', '1h')

            # OKX channel: "candle{interval}"
            channel = f"candle{interval}"
            await self.ws_client.subscribe(channel, symbol)

        # Start listening
        asyncio.create_task(self.ws_client.listen(self._on_message))

    async def _on_message(self, data: dict):
        """Handle incoming WebSocket message."""
        try:
            arg = data.get('arg', {})
            channel = arg.get('channel', '')
            inst_id = arg.get('instId', '')
            data_list = data.get('data', [])

            if channel.startswith('candle') and data_list:
                # OKX returns: [ts, o, h, l, c, vol, ...]
                candle_data = data_list[0]
                candle = Candle(
                    timestamp=int(candle_data[0]),
                    open=float(candle_data[1]),
                    high=float(candle_data[2]),
                    low=float(candle_data[3]),
                    close=float(candle_data[4]),
                    volume=float(candle_data[5])
                )

                buffer = self.buffers.get(inst_id)
                if buffer:
                    buffer.add_candle(candle)

                    # Check if ready for prediction
                    min_points = self.config['prediction']['min_data_points']
                    if buffer.is_ready(min_points):
                        await self._predict(inst_id)
        except Exception as e:
            logger.error(f"Error processing message: {e}", exc_info=True)

    async def _predict(self, symbol: str):
        """Run prediction for a symbol."""
        try:
            buffer = self.buffers[symbol]
            df = buffer.to_dataframe()

            # Run prediction (synchronous - predictor is not async)
            horizon = self.config['prediction']['prediction_horizon']
            result: PredictionResult = self.predictor.predict_from_dataframe(df, horizon=horizon)

            # Store prediction
            prediction_dict = {
                "symbol": symbol,
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "current_price": df["close"].iloc[-1] if not df.empty else None,
                "signal": result.signal,
                "confidence": result.confidence,
                "expected_return": result.expected_return,
                "predictions": result.predictions,
                "metadata": result.metadata
            }
            self.predictions[symbol] = prediction_dict

            # Save to file (optional)
            self._save_prediction(prediction_dict)

            logger.info(f"Prediction for {symbol}: {result.signal} (conf={result.confidence:.2%})")
        except Exception as e:
            logger.error(f"Prediction failed for {symbol}: {e}", exc_info=True)

    def _save_prediction(self, prediction: dict):
        """Save prediction to JSON file."""
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        symbol = prediction['symbol'].replace('/', '_')
        filename = self.predictions_dir / f"{symbol}_{timestamp}.json"

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(prediction, f, indent=2, ensure_ascii=False)

    async def run(self):
        """Main service loop."""
        self.running = True
        logger.info("Starting RealtimePredictionService")

        # Initialize
        await self.initialize()

        # Start WebSocket
        await self.start_websocket()

        # Keep running until stopped
        while self.running:
            await asyncio.sleep(1)

    async def stop(self):
        """Stop the service gracefully."""
        self.running = False
        if self.ws_client:
            await self.ws_client.close()
        logger.info("Service stopped")


class PredictionAPI:
    """FastAPI wrapper for serving predictions."""

    def __init__(self, service: RealtimePredictionService):
        self.service = service
        self.app = FastAPI(title="Kronos OKX Realtime Prediction")
        self._setup_routes()

    def _setup_routes(self):
        @self.app.get("/health")
        async def health():
            return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

        @self.app.get("/predictions")
        async def get_all_predictions():
            return JSONResponse(self.service.predictions)

        @self.app.get("/predictions/{symbol}")
        async def get_symbol_prediction(symbol: str):
            pred = self.service.predictions.get(symbol)
            if pred is None:
                return JSONResponse({"error": "No prediction available"}, status_code=404)
            return JSONResponse(pred)

        @self.app.websocket("/ws")
        async def websocket_endpoint(websocket: WebSocket):
            await websocket.accept()
            try:
                while True:
                    # Send latest predictions on demand
                    await websocket.send_json(self.service.predictions)
                    await asyncio.sleep(1)  # Rate limit
            except WebSocketDisconnect:
                logger.info("WebSocket client disconnected")

    def run(self, host: str = "0.0.0.0", port: int = 8000):
        """Run the API server."""
        if not FASTAPI_AVAILABLE:
            raise ImportError("FastAPI and uvicorn are required: pip install fastapi uvicorn")

        uvicorn.run(self.app, host=host, port=port)


async def main():
    """Entry point for running the service directly."""
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config/okx_api.yml", help="Path to config file")
    parser.add_argument("--host", default="0.0.0.0", help="API server host")
    parser.add_argument("--port", type=int, default=8000, help="API server port")
    args = parser.parse_args()

    service = RealtimePredictionService(config_path=args.config)
    api = PredictionAPI(service)

    try:
        # Start API server in background
        server_task = asyncio.create_task(asyncio.to_thread(
            lambda: api.run(host=args.host, port=args.port)
        ))

        # Run WebSocket data service
        await service.run()
    except KeyboardInterrupt:
        logger.info("Shutting down...")
        await service.stop()
        server_task.cancel()


if __name__ == "__main__":
    asyncio.run(main())
