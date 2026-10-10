"""
Prediction Engine - 统一的预测引擎

职责：
- 接收symbol + 参数
- 自动选择数据源并获取数据
- 加载预测器（真实模型或模拟器）
- 执行预测并返回标准结果
"""

from datetime import datetime, timedelta
from typing import Dict, Any, Optional
import logging

from ..config import Config, load_config
from ..data.fetcher import DataFetcher
from .predictor import SimplePredictor
from .kronos_real import KronosRealPredictor

logger = logging.getLogger(__name__)


class PredictionEngine:
    """统一预测引擎"""

    def __init__(self, config: Optional[Config] = None):
        self.config = config or load_config()
        self.fetcher = DataFetcher(
            cache_dir=self.config.data.cache_dir,
            cache_expiry_days=self.config.data.cache_expiry_days,
        )
        self._predictor = None

    def _get_predictor(self):
        """延迟加载预测器（按需下载模型）"""
        if self._predictor is None:
            self._predictor = self._load_predictor()
        return self._predictor

    def _load_predictor(self):
        """根据配置加载预测器"""
        model_name = self.config.model.name

        # 尝试加载真实Kronos模型
        if model_name.startswith("kronos"):
            try:
                # 使用配置的模型目录
                model_dir = str(self.config.model.cache_dir)
                predictor = KronosRealPredictor(model_dir=model_dir)
                logger.info(f"Loaded KronosRealPredictor from {model_dir}")
                return predictor
            except Exception as e:
                logger.warning(f"Failed to load Kronos model: {e}. Falling back to SimplePredictor.")
                return SimplePredictor()

        # 模拟预测器
        elif model_name == "simple":
            return SimplePredictor()

        else:
            raise ValueError(f"Unknown model: {model_name}")

    def predict(
        self,
        symbol: str,
        horizon: int = 10,
        hours: Optional[int] = None,
        source: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        单资产预测入口

        参数:
            symbol: 资产符号 (BTC/USDT, AAPL, 600519)
            horizon: 预测天数/小时数
            hours: 小时预测（优先级高于horizon）
            source: 强制数据源（auto/ccxt/yfinance/akshare）

        返回:
            dict: 标准预测结果
        """
        predictor = self._get_predictor()

        # 1. 自动计算数据时间范围
        end = datetime.now().strftime("%Y-%m-%d")
        lookback_days = horizon * 4 + 30  # 留足历史数据
        start = (datetime.now() - timedelta(days=lookback_days)).strftime("%Y-%m-%d")

        # 2. 获取数据
        try:
            df = self.fetcher.fetch_ohlcv(symbol, start, end, interval="1d")
            if hours:
                # 如果是小时预测，需要更近的数据
                end = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                start = (datetime.now() - timedelta(days=min(60, lookback_days))).strftime("%Y-%m-%d %H:%M:%S")
                df = self.fetcher.fetch_ohlcv(symbol, start, end, interval="1h")
        except Exception as e:
            return {"error": f"Data fetch failed: {str(e)}"}

        if df.empty:
            return {"error": "No data available"}

        current_price = float(df["close"].iloc[-1])

        # 3. 预测
        try:
            result = predictor.predict_from_dataframe(df, horizon=horizon)
        except Exception as e:
            return {"error": f"Prediction failed: {str(e)}"}

        # 4. 构建返回数据（与predict_asset一致）
        forecast = []
        for p in result.predictions:
            forecast.append({
                "step": p["step"],
                "price": float(p["price"]),
                "lower_bound": float(p.get("lower_bound", p["price"] * 0.9)),
                "upper_bound": float(p.get("upper_bound", p["price"] * 1.1)),
            })

        return {
            "symbol": symbol,
            "current_price": current_price,
            "signal": result.signal,
            "confidence": float(result.confidence),
            "expected_return": float(result.expected_return),
            "forecast": forecast,
            "generated_at": datetime.utcnow().isoformat() + "Z",
            "unit": "h" if hours else "d",
            "history_x": list(range(-min(30, len(df)-1), 1)) if len(df) >= 30 else [],
            "history_prices": df["close"].iloc[-30:].tolist() if len(df) >= 30 else df["close"].tolist(),
            "historical_df": df,  # 完整历史数据，用于plotter生成交互式图表
        }

    def batch_predict(
        self,
        assets: list,
        chart: bool = True,
        chart_dir: str = "charts"
    ) -> Dict[str, Any]:
        """
        批量预测

        assets: [{"symbol": "BTC/USDT", "days": 10, "source": "auto"}, ...]
        chart: 是否生成对比图表
        chart_dir: 图表保存目录
        """
        import os

        results = {}
        chart_data = []

        for asset in assets:
            sym = asset["symbol"]
            days = asset.get("days", 10)
            hours = asset.get("hours")
            source = asset.get("source", "auto")

            res = self.predict(symbol=sym, horizon=days, hours=hours, source=source)
            results[sym] = res

            if "error" not in res:
                chart_data.append({
                    "symbol": sym,
                    "current_price": res.get("current_price"),
                    "history_prices": res.get("history_prices", []),
                    "forecast": res.get("forecast", []),
                    "signal": res.get("signal"),
                    "expected_return": res.get("expected_return")
                })

        # 生成交互式图表（每个资产的详细HTML报告）
        if chart and chart_data:
            os.makedirs(chart_dir, exist_ok=True)

            # === 方案1：为每个资产生成Plotly交互式HTML报告 ===
            try:
                from ..visualization.plotter import KronosPlotter
                plotter = KronosPlotter()

                for asset_res in chart_data:
                    sym = asset_res["symbol"]
                    full_res = results[sym]  # 获取完整结果（包含 historical_df）

                    if "historical_df" not in full_res:
                        logger.warning(f"Missing historical_df for {sym}, skipping HTML report")
                        continue

                    try:
                        fig = plotter.plot_forecast(
                            historical_df=full_res["historical_df"],
                            predictions=full_res["forecast"],
                            title=f"{sym} - {full_res['signal']} ({full_res['expected_return']:+.2%})",
                            show_indicators=True
                        )

                        html_path = os.path.join(chart_dir, f"{sym.replace('/', '_')}_forecast.html")
                        fig.write_html(html_path)
                        full_res["html_report"] = html_path
                        full_res["chart_type"] = "plotly_interactive"
                        logger.info(f"Generated Plotly report for {sym}: {html_path}")

                    except Exception as e:
                        logger.warning(f"Failed to generate Plotly report for {sym}: {e}")

            except ImportError as e:
                logger.warning(f"KronosPlotter not available: {e}. Skipping HTML reports.")

            # === 方案2：保留批量对比PNG（所有资产在一个图中的概览）===
            try:
                import matplotlib.pyplot as plt
                import numpy as np

                batch_chart_path = os.path.join(chart_dir, f"batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png")

                n_assets = len(chart_data)
                fig, axes = plt.subplots(n_assets, 1, figsize=(12, 4*n_assets), sharex=True)
                if n_assets == 1:
                    axes = [axes]

                colors = plt.cm.Set2.colors

                for idx, (asset_res, ax) in enumerate(zip(chart_data, axes)):
                    sym = asset_res["symbol"]
                    full_res = results[sym]
                    current = full_res.get('current_price', 0)
                    history = full_res.get('history_prices', [])
                    forecast = full_res.get('forecast', [])

                    hist_len = len(history)
                    x_hist = list(range(-hist_len+1, 1))
                    x_fore = [p['step'] for p in forecast]

                    y_hist = history
                    y_fore = [p['price'] for p in forecast]

                    ax.plot(x_hist, y_hist, color='gray', linewidth=1.5, label='历史')
                    color = colors[idx % len(colors)]
                    ax.plot(x_fore, y_fore, color=color, linewidth=2.5, label='预测')

                    if forecast:
                        y_lower = [p.get('lower_bound', p['price']*0.95) for p in forecast]
                        y_upper = [p.get('upper_bound', p['price']*1.05) for p in forecast]
                        ax.fill_between(x_fore, y_lower, y_upper, color=color, alpha=0.2)

                    ax.axvline(x=0, color='black', linestyle='--', linewidth=1, alpha=0.5)
                    ax.text(0, current, f" ${current:.2f}", va='bottom', ha='left', fontsize=9,
                            bbox=dict(boxstyle='round,pad=0.2', facecolor='yellow', alpha=0.6))

                    signal = full_res.get('signal', 'N/A')
                    exp_ret = full_res.get('expected_return', 0)
                    ax.set_title(f"{sym} - {signal} ({exp_ret:+.2%})", fontsize=11, pad=10)

                    ax.set_ylabel("价格 (USD)")
                    ax.grid(True, alpha=0.3, linestyle='--')
                    ax.legend(loc='best')

                axes[-1].set_xlabel("天数（0=今天）")
                fig.suptitle("批量预测：价格走势对比", fontsize=16, y=1.02)
                plt.tight_layout()
                plt.savefig(batch_chart_path, dpi=120, bbox_inches='tight')
                plt.close(fig)

                results["batch_chart_path"] = batch_chart_path

                try:
                    with open(batch_chart_path, "rb") as f:
                        import base64
                        chart_b64 = base64.b64encode(f.read()).decode()
                        results["batch_chart_base64"] = f"data:image/png;base64,{chart_b64}"
                except Exception as e:
                    logger.warning(f"生成 batch base64 失败: {e}")

            except ImportError:
                logger.warning("matplotlib 未安装，跳过批量对比 PNG 生成")

        return results


# 便捷函数：单次预测
def predict_asset(symbol: str, days: int = 10, hours: int = None, source: str = None) -> Dict[str, Any]:
    engine = PredictionEngine()
    return engine.predict(symbol=symbol, horizon=days, hours=hours, source=source)


# 便捷函数：批量预测
def batch_predict(predict_fn, assets, chart=True, chart_dir="charts", notify=False):
    """
    批量预测接口（兼容旧版）

    predict_fn: 预测函数（通常为predict_asset）
    assets: 资产列表
    chart: 是否生成图表
    notify: 是否通知
    """
    engine = PredictionEngine()
    return engine.batch_predict(assets=assets, chart=chart, chart_dir=chart_dir)
