# -*- coding: utf-8 -*-

"""
Kronos Financial Analyzer - Data Fetcher Module

Data sources for OHLCV market data.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Dict, Any, List
import logging
from dataclasses import dataclass
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


@dataclass
class DataSourceConfig:
    """Configuration for a data source."""
    name: str
    priority: int = 1
    requires_api_key: bool = False
    supported_markets: List[str] = None
    supported_intervals: List[str] = None

    def __post_init__(self):
        if self.supported_markets is None:
            self.supported_markets = []
        if self.supported_intervals is None:
            self.supported_intervals = []


class BaseDataSource(ABC):
    """Abstract base class for data sources."""

    @abstractmethod
    def fetch_ohlcv(
        self,
        symbol: str,
        start: str,
        end: str,
        interval: str = "1d",
    ) -> pd.DataFrame:
        """Fetch OHLCV data."""
        pass

    @abstractmethod
    def can_handle(self, symbol: str) -> bool:
        """Check if this data source can handle the given symbol."""
        pass


class YFinanceDataSource(BaseDataSource):
    """Yahoo Finance data source for stocks, ETFs, indices, and crypto."""

    def __init__(self):
        self._yf = None
        self.markets = ["stock", "etf", "index"]
        self.intervals = ["1d", "1wk", "1mo"]

    def _get_yf(self):
        if self._yf is None:
            try:
                import yfinance as yf
                self._yf = yf
            except ImportError as e:
                raise ImportError(
                    "yfinance is required: pip install yfinance"
                ) from e
        return self._yf

    def can_handle(self, symbol: str) -> bool:
        # yfinance handles symbols without "/" and crypto ending with "-USD"
        return ("/" not in symbol) and (len(symbol) <= 5 or symbol.endswith("-USD"))

    def fetch_ohlcv(
        self,
        symbol: str,
        start: str,
        end: str,
        interval: str = "1d",
    ) -> pd.DataFrame:
        yf = self._get_yf()

        ticker = yf.Ticker(symbol)
        df = ticker.history(start=start, end=end, interval=interval)

        if df.empty:
            raise ValueError(f"No data fetched for {symbol}")

        # Standardize column names
        df = df.rename(columns={
            "Open": "open",
            "High": "high",
            "Low": "low",
            "Close": "close",
            "Volume": "volume",
        })

        # Keep only OHLCV columns
        df = df[["open", "high", "low", "close", "volume"]]

        # Forward fill missing values (pandas>=2.0: fillna(method=...) deprecated)
        df = df.ffill()

        return df


class CCXTDataSource(BaseDataSource):
    """CCXT data source for cryptocurrencies."""

    def __init__(self, exchange_name: str = "binance"):
        self.exchange_name = exchange_name
        self.markets = ["crypto"]
        self.intervals = ["1m", "5m", "15m", "30m", "1h", "4h", "1d"]

        # Exchange name aliases
        self.exchange_aliases = {
            "binance": "binance",
            "okx": "okx",
            "coinbase": "coinbasepro",
            "kucoin": "kucoin",
        }

    def _get_exchange(self):
        try:
            import ccxt
            exchange_class = getattr(ccxt, self.exchange_aliases.get(
                self.exchange_name, self.exchange_name
            ))
            return exchange_class({"enableRateLimit": True})
        except ImportError as e:
            raise ImportError("ccxt is required for crypto data: pip install ccxt") from e

    def can_handle(self, symbol: str) -> bool:
        # CCXT uses symbols with "/" like "BTC/USDT"
        return "/" in symbol

    def fetch_ohlcv(
        self,
        symbol: str,
        start: str,
        end: str,
        interval: str = "1d",
    ) -> pd.DataFrame:
        """
        Fetch OHLCV data from CCXT exchanges with robust handling.

        Notes:
        - Some exchanges (e.g., OKX) have a max limit of 100 per request when using 'since'.
        - This method uses two strategies:
          1. If the requested range fits within reasonable limits (e.g., <= 1000),
             request directly with 'since' and paginate.
          2. For longer ranges, use a sliding window approach to ensure completeness.
        """
        exchange = self._get_exchange()

        # Convert date strings to timestamps (milliseconds)
        start_ts = exchange.parse8601(f"{start}T00:00:00Z")
        end_ts = exchange.parse8601(f"{end}T23:59:59Z")

        all_ohlcv = []
        current_since = start_ts
        max_attempts = 100  # Safety limit to prevent infinite loops
        attempts = 0

        # Estimate maximum rows per request based on interval
        # For 1h: ~720 rows per 30 days; for 1d: ~30 rows per 30 days
        # We'll use a rolling window of 1000 rows max per request
        max_rows_per_request = 1000

        logger.info(f"Fetching {symbol} from {start} to {end} (interval={interval})")

        while current_since < end_ts and attempts < max_attempts:
            attempts += 1

            # For each iteration, set a temporary 'since' and also limit the fetch count
            # Note: CCXT's fetch_ohlcv signature: (symbol, timeframe, since=None, limit=None)
            try:
                # Try fetching with limit (most exchanges support it)
                ohlcv = exchange.fetch_ohlcv(symbol, interval, since=current_since, limit=max_rows_per_request)
            except TypeError as e:
                # Exchange doesn't support 'limit' parameter (unlikely with recent CCXT)
                logger.warning(f"Exchange does not support limit parameter: {e}. Falling back to since-only.")
                ohlcv = exchange.fetch_ohlcv(symbol, interval, since=current_since)

            if not ohlcv:
                logger.warning(f"No data returned for since={current_since}. Stopping.")
                break

            # Check for duplicates (in case exchange returns overlapping data)
            if all_ohlcv:
                last_timestamp = all_ohlcv[-1][0]
                first_new_idx = 0
                for i, entry in enumerate(ohlcv):
                    if entry[0] > last_timestamp:
                        first_new_idx = i
                        break
                if first_new_idx > 0:
                    logger.debug(f"Removed {first_new_idx} overlapping entries")
                    ohlcv = ohlcv[first_new_idx:]

            all_ohlcv.extend(ohlcv)

            # Advance 'since' beyond the last received timestamp
            last_ts = ohlcv[-1][0]
            current_since = last_ts + 1

            # If we've reached or passed the end timestamp, stop
            if current_since >= end_ts:
                break

            # If we got fewer rows than the limit, we likely reached the end of available data
            if len(ohlcv) < max_rows_per_request:
                logger.info(f"Fetched {len(ohlcv)} rows (less than limit), assuming end of data")
                break

        if not all_ohlcv:
            raise ValueError(f"No data fetched for {symbol} in range {start} to {end}")

        if attempts >= max_attempts:
            logger.warning(f"Reached max attempts ({max_attempts}). Data may be incomplete.")

        df = pd.DataFrame(
            all_ohlcv,
            columns=["timestamp", "open", "high", "low", "close", "volume"],
        )
        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
        df.set_index("timestamp", inplace=True)

        # Deduplicate index (some exchanges may return overlapping periods)
        df = df[~df.index.duplicated(keep='first')]

        # Filter to requested date range
        start_dt = pd.to_datetime(start)
        end_dt = pd.to_datetime(end)
        df = df[(df.index >= start_dt) & (df.index <= end_dt)]

        # Sort by timestamp
        df = df.sort_index()

        logger.info(f"Fetched {len(df)} rows for {symbol} after filtering")

        # Validate data continuity if requested range is large
        expected_days = (end_dt - start_dt).days
        if interval == "1d" and expected_days > 30 and len(df) < expected_days * 0.8:
            logger.warning(f"Data may be incomplete: expected ~{expected_days} days, got {len(df)} days")

        return df[["open", "high", "low", "close", "volume"]]


class AkshareDataSource(BaseDataSource):
    """Akshare data source for A-shares and Chinese indices."""

    def __init__(self):
        self.markets = ["a_share", "cn_index"]
        self.intervals = ["1d", "1wk", "1mo"]

    def can_handle(self, symbol: str) -> bool:
        # A-share codes are 6-digit numbers (000001, 600519, etc.)
        return symbol.isdigit() and len(symbol) == 6

    def fetch_ohlcv(
        self,
        symbol: str,
        start: str,
        end: str,
        interval: str = "1d",
    ) -> pd.DataFrame:
        try:
            import akshare as ak
        except ImportError:
            raise ImportError("akshare is required for A-share data: pip install akshare")

        # Add market prefix
        if symbol.startswith("60") or symbol.startswith("68"):
            symbol_full = f"sh{symbol}"
        else:
            symbol_full = f"sz{symbol}"

        df = ak.stock_zh_a_hist(
            symbol=symbol,
            period="daily",
            start_date=start.replace("-", ""),
            end_date=end.replace("-", ""),
            adjust="qfq",  # Forward adjusted price
        )

        if df.empty:
            raise ValueError(f"No data fetched for {symbol}")

        # Map columns (akshare column names are in Chinese)
        col_map = {}
        for col in df.columns:
            if "开盘" in col or "open" in col.lower():
                col_map[col] = "open"
            elif "收盘" in col or "close" in col.lower():
                col_map[col] = "close"
            elif "最高" in col or "high" in col.lower():
                col_map[col] = "high"
            elif "最低" in col or "low" in col.lower():
                col_map[col] = "low"
            elif "成交量" in col or "volume" in col.lower():
                col_map[col] = "volume"
            elif "日期" in col or "date" in col.lower():
                col_map[col] = "date"

        df = df.rename(columns=col_map)

        # Ensure we have the required columns
        required = ["open", "high", "low", "close", "volume"]
        for col in required:
            if col not in df.columns:
                raise ValueError(f"Missing column {col} in akshare data")

        # Parse date
        if "date" in df.columns:
            df["date"] = pd.to_datetime(df["date"])
            df.set_index("date", inplace=True)

        return df[required]


class DataFetcher:
    """
    Unified data fetcher that automatically selects the appropriate data source.
    """

    # Default data source priority
    DATA_SOURCES = [
        DataSourceConfig(name="yfinance", priority=1, supported_markets=["stock", "etf", "index"]),
        DataSourceConfig(name="ccxt", priority=2, supported_markets=["crypto"]),
        DataSourceConfig(name="akshare", priority=3, supported_markets=["a_share", "cn_index"]),
    ]

    def __init__(
        self,
        cache_dir: Optional[Path] = None,
        cache_expiry_days: int = 1,
    ):
        self.cache_dir = cache_dir or Path.home() / ".cache" / "kronos_data"
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.cache_expiry_days = cache_expiry_days
        self._sources: Dict[str, BaseDataSource] = {}

    def _get_source(self, symbol: str) -> BaseDataSource:
        """Select the appropriate data source for the given symbol."""
        for config in sorted(self.DATA_SOURCES, key=lambda x: x.priority):
            if config.name not in self._sources:
                if config.name == "yfinance":
                    self._sources[config.name] = YFinanceDataSource()
                elif config.name == "ccxt":
                    self._sources[config.name] = CCXTDataSource()
                elif config.name == "akshare":
                    self._sources[config.name] = AkshareDataSource()

            source = self._sources[config.name]
            if source.can_handle(symbol):
                return source

        raise ValueError(f"No suitable data source found for symbol: {symbol}")

    def _get_cache_path(self, symbol: str, start: str, end: str, interval: str) -> Path:
        """Generate cache file path."""
        cache_key = f"{symbol}_{start}_{end}_{interval}"
        # Sanitize: replace filesystem special characters (e.g., '/' in crypto pairs)
        safe_key = cache_key.replace("/", "_").replace("\\", "_")
        return self.cache_dir / f"{safe_key}.parquet"

    def _is_cache_valid(self, cache_path: Path) -> bool:
        """Check if cache file is still valid."""
        if not cache_path.exists():
            return False

        cache_age = (datetime.now() - datetime.fromtimestamp(cache_path.stat().st_mtime)).days
        return cache_age < self.cache_expiry_days

    def fetch_ohlcv(
        self,
        symbol: str,
        start: str,
        end: str,
        interval: str = "1d",
        use_cache: bool = True,
        force_refresh: bool = False,
    ) -> pd.DataFrame:
        """
        Fetch OHLCV data for a given symbol.

        Args:
            symbol: Trading symbol (e.g., "AAPL", "BTC-USD", "ETH/USDT", "000001")
            start: Start date in YYYY-MM-DD format
            end: End date in YYYY-MM-DD format
            interval: Data interval (1d, 1h, etc.)
            use_cache: Whether to use cached data
            force_refresh: Force refresh from source even if cache exists

        Returns:
            DataFrame with columns: open, high, low, close, volume
        """
        cache_path = self._get_cache_path(symbol, start, end, interval)

        # Check cache first
        if use_cache and not force_refresh and self._is_cache_valid(cache_path):
            logger.info(f"Loading {symbol} from cache")
            df = pd.read_pickle(cache_path)
            return df

        # Get appropriate data source
        source = self._get_source(symbol)

        # Fetch from source
        logger.info(f"Fetching {symbol} from {source.__class__.__name__}")
        df = source.fetch_ohlcv(symbol, start, end, interval)

        # Ensure datetime index
        if not isinstance(df.index, pd.DatetimeIndex):
            df.index = pd.to_datetime(df.index)

        # Sort by date
        df = df.sort_index()

        # Cache as pickle (parquet has type issues)
        df.to_pickle(cache_path)

        return df

    def clear_cache(self, older_than_days: Optional[int] = None):
        """Clear old cache files."""
        if older_than_days is None:
            older_than_days = self.cache_expiry_days

        cutoff = datetime.now() - timedelta(days=older_than_days)
        for cache_file in self.cache_dir.glob("*.pickle"):
            if datetime.fromtimestamp(cache_file.stat().st_mtime) < cutoff:
                cache_file.unlink()
                logger.info(f"Cleared cache: {cache_file.name}")
