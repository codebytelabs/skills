#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OKX 实时预测服务启动脚本

一键启动 OKX WebSocket 数据流 + Kronos 实时预测 + FastAPI 服务

用法:
    python run_okx_service.py [--port 8000] [--config config/okx_api.yml] [--symbol BTC/USDT] [--symbol ETH/USDT]

示例:
    python run_okx_service.py --port 8000 --symbol BTC/USDT --symbol ETH/USDT
"""

import argparse
import sys
from pathlib import Path

# Ensure project root is in path
PROJECT_ROOT = Path(__file__).parent.resolve()
sys.path.insert(0, str(PROJECT_ROOT))

def check_dependencies():
    """Check for required packages."""
    missing = []

    try:
        import fastapi
    except ImportError:
        missing.append("fastapi")

    try:
        import uvicorn
    except ImportError:
        missing.append("uvicorn")

    try:
        import websockets
    except ImportError:
        missing.append("websockets")

    try:
        import ccxt
    except ImportError:
        missing.append("ccxt")

    try:
        import yaml
    except ImportError:
        missing.append("pyyaml")

    if missing:
        print("❌ Missing dependencies:")
        for pkg in missing:
            print(f"   - {pkg}")
        print("\nInstall them with:")
        print(f"   pip install {' '.join(missing)}")
        sys.exit(1)

    print("✅ All dependencies satisfied")

def main():
    parser = argparse.ArgumentParser(description="OKX Realtime Prediction Service")
    parser.add_argument("--config", type=str, default="config/okx_api.yml",
                        help="Path to config YAML (default: config/okx_api.yml)")
    parser.add_argument("--port", type=int, default=8000,
                        help="API server port (default: 8000)")
    parser.add_argument("--host", type=str, default="0.0.0.0",
                        help="API server host (default: 0.0.0.0)")
    parser.add_argument("--symbol", action="append", default=None,
                        help="Symbol(s) to monitor, e.g., BTC/USDT (can be used multiple times)")
    parser.add_argument("--interval", type=str, default="1h",
                        help="K-line interval (default: 1h)")
    parser.add_argument("--model", type=str, default="kronos-real",
                        help="Model name (default: kronos-real)")
    parser.add_argument("--device", type=str, default="cpu",
                        help="Device: cpu or cuda (default: cpu)")

    args = parser.parse_args()

    # Pre-flight check
    check_dependencies()

    # Ensure config directory exists
    config_path = Path(args.config)
    if not config_path.exists():
        print(f"❌ Config file not found: {config_path}")
        print("📝 Copy the example config first:")
        print("   copy config\\okx_api.example.yml config\\okx_api.yml")
        print("   # then edit the file if needed")
        sys.exit(1)

    # Override config via CLI arguments if symbols provided
    if args.symbol:
        import yaml
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)

        # Build symbols list from CLI
        config['symbols'] = [
            {"symbol": sym, "interval": args.interval}
            for sym in args.symbol
        ]

        if args.model:
            config.setdefault('prediction', {})['model'] = args.model
        if args.device:
            config.setdefault('prediction', {})['device'] = args.device

        # Save temporary modified config
        import tempfile
        temp_config = Path(tempfile.gettempdir()) / "okx_api_temp.yml"
        with open(temp_config, 'w', encoding='utf-8') as f:
            yaml.dump(config, f, allow_unicode=True)
        args.config = str(temp_config)

    print(f"🚀 Starting OKX Realtime Prediction Service...")
    print(f"   Service: http://{args.host}:{args.port}")
    print(f"   Health: http://{args.host}:{args.port}/health")
    print(f"   Config: {config_path}")

    # Import and run the service
    try:
        from kronos_financial_analyzer.prediction.okx_realtime import main as service_main
        import asyncio

        # Run async main with modified sys.argv
        original_argv = sys.argv
        sys.argv = [__file__, "--config", args.config, "--host", args.host, "--port", str(args.port)]
        asyncio.run(service_main())
        sys.argv = original_argv

    except ImportError as e:
        print(f"❌ Failed to import service module: {e}")
        print("   Make sure you're in the project root directory")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n🛑 Service stopped")
        sys.exit(0)

if __name__ == "__main__":
    main()
