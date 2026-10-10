"""
批量预测与图表生成

支持多资产同时预测，并生成可视化图表。
"""

import os
from datetime import datetime
from typing import List, Dict, Callable, Any

# 不使用 .predict_asset，避免循环导入


def batch_predict(
    predict_fn: Callable[[str, int, str], Dict],
    assets: List[Dict],
    chart: bool = True,
    chart_dir: str = "charts",
    notify: bool = False,
    notifier: Callable[[str], None] = None,
) -> Dict[str, dict]:
    """
    Predict multiple assets using a provided prediction function.

    Args:
        predict_fn: Callable(symbol, days, source) -> dict
        assets: List of dicts, each with keys:
            - symbol: str (e.g., "BTC/USDT")
            - days: int (prediction horizon in days)
            - source: Optional[str] (auto if None)
        chart: generate comparison chart
        chart_dir: directory to save chart PNG
        notify: send notification after completion
        notifier: callable(message) to send notification

    Returns:
        dict mapping symbol -> prediction result dict
    """
    results = {}
    os.makedirs(chart_dir, exist_ok=True)

    for asset in assets:
        symbol = asset['symbol']
        days = asset.get('days', 10)
        source = asset.get('source')  # None means auto

        try:
            result = predict_fn(symbol, days, source)
        except Exception as e:
            result = {"error": str(e)}
        results[symbol] = result

    if chart and results:
        _generate_chart(results, chart_dir)

    if notify and notifier:
        notifier(f"✅ 批量预测完成，共 {len(results)} 个资产。图表已保存至 {chart_dir}/")

    return results


def _generate_chart(results: Dict[str, dict], chart_dir: str):
    """Generate comparison line chart."""
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
    except ImportError:
        print("[WARN] matplotlib not installed, skipping chart generation")
        return

    plt.figure(figsize=(12, 6))

    for symbol, res in results.items():
        if 'error' in res or not res.get('forecast'):
            continue
        days = [f["day"] for f in res['forecast']]
        prices = [f["price"] for f in res['forecast']]
        plt.plot(days, prices, marker='o', label=symbol)

    plt.title("Multi-Asset Price Forecast")
    plt.xlabel("Days from now")
    plt.ylabel("Price (USD)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    chart_path = os.path.join(chart_dir, f"batch_{timestamp}.png")
    plt.savefig(chart_path, dpi=150)
    plt.close()

    # Store chart path in results
    for res in results.values():
        if 'error' not in res:
            res['chart_path'] = chart_path


def notify_user(message: str):
    """Print notification."""
    print(f"[NOTIFICATION] {message}")
