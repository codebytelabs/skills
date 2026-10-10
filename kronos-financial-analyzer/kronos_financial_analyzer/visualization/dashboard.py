"""
仪表板生成器

生成完整的分析报告HTML页面
"""

from pathlib import Path
from typing import Dict, Any, List, Optional
import pandas as pd
from datetime import datetime
from .plotter import KronosPlotter


class DashboardGenerator:
    """
    生成完整分析报告

    包含：
    1. 执行摘要
    2. 预测分析
    3. 技术指标
    4. 回测结果
    5. 风险提示
    """

    def __init__(self, template_dir: Optional[Path] = None):
        self.template_dir = template_dir or Path(__file__).parent / "templates"
        self.plotter = KronosPlotter()

    def generate(
        self,
        symbol: str,
        prediction_result: Dict[str, Any],
        backtest_result: Optional[Dict[str, Any]] = None,
        historical_df: Optional[pd.DataFrame] = None,
        output_path: Path = None,
    ) -> Path:
        """
        生成完整报告

        参数:
        - symbol: 资产代码
        - prediction_result: 预测结果
        - backtest_result: 回测结果（可选）
        - historical_df: 历史数据（用于图表）
        - output_path: 输出文件路径

        返回:
        - 生成的HTML文件路径
        """
        if output_path is None:
            output_path = Path(f"./reports/{symbol}_report_{datetime.now().strftime('%Y%m%d')}.html")

        output_path.parent.mkdir(parents=True, exist_ok=True)

        # 生成图表
        charts_html = []
        if historical_df is not None:
            fig = self.plotter.plot_forecast(historical_df, prediction_result["predictions"])
            charts_html.append(fig.to_html(full_html=False))

        if backtest_result:
            fig_eq = self.plotter.plot_equity_curve(
                pd.DataFrame(backtest_result["equity_curve"])
            )
            charts_html.append(fig_eq.to_html(full_html=False))

        # 生成HTML报告
        html = self._build_html_report(
            symbol=symbol,
            prediction=prediction_result,
            backtest=backtest_result,
            charts=charts_html,
        )

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html)

        return output_path

    def _build_html_report(
        self,
        symbol: str,
        prediction: Dict[str, Any],
        backtest: Optional[Dict[str, Any]],
        charts: List[str],
    ) -> str:
        """构建HTML报告内容"""

        pred_table = self._format_prediction_table(prediction["predictions"])

        metrics_html = ""
        if backtest:
            metrics = backtest["metrics"]
            metrics_html = f"""
            <h2>Backtest Metrics</h2>
            <table border="1" cellpadding="10">
                <tr><th>Metric</th><th>Value</th></tr>
                <tr><td>Total Return</td><td>{metrics['total_return']:.2%}</td></tr>
                <tr><td>Sharpe Ratio</td><td>{metrics['sharpe_ratio']:.2f}</td></tr>
                <tr><td>Max Drawdown</td><td>{metrics['max_drawdown']:.2%}</td></tr>
                <tr><td>Win Rate</td><td>{metrics['win_rate']:.2%}</td></tr>
                <tr><td>Total Trades</td><td>{metrics['total_trades']}</td></tr>
            </table>
            """

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Kronos Financial Analysis - {symbol}</title>
            <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                h1 {{ color: #2c3e50; }}
                .summary {{ background: #f5f6fa; padding: 20px; border-radius: 8px; margin: 20px 0; }}
                .charts {{ margin: 30px 0; }}
                table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
                th, td {{ text-align: left; padding: 12px; }}
                th {{ background-color: #3498db; color: white; }}
                tr:nth-child(even) {{ background-color: #f2f2f2; }}
                .signal-BUY {{ color: green; font-weight: bold; }}
                .signal-SELL {{ color: red; font-weight: bold; }}
                .signal-HOLD {{ color: orange; }}
            </style>
        </head>
        <body>
            <h1>📊 Kronos Financial Analysis Report</h1>
            <h2>Asset: {symbol}</h2>
            <p><em>Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</em></p>

            <div class="summary">
                <h2>Executive Summary</h2>
                <p>
                    <strong>Current Price:</strong> ${prediction['metadata']['current_price']:.2f}<br>
                    <strong>Forecast Horizon:</strong> {len(prediction['predictions'])} days<br>
                    <strong>Expected Return:</strong> <span class="signal-{prediction['signal']}">{prediction['expected_return']:.2%}</span><br>
                    <strong>Signal:</strong> <span class="signal-{prediction['signal']}">{prediction['signal']}</span><br>
                    <strong>Confidence:</strong> {prediction['confidence']:.2%}<br>
                    <strong>Model:</strong> {prediction['metadata']['model']}
                </p>
            </div>

            <h2>Price Forecast</h2>
            {''.join(charts[0:1])}

            <h2>Prediction Details</h2>
            {pred_table}

            {metrics_html if backtest else ''}

            <h2>Technical Indicators</h2>
            <p>RSI, MACD, SMA, Bollinger Bands calculated and displayed in charts above.</p>

            <div style="margin-top: 40px; padding: 20px; background: #ecf0f1; border-radius: 8px;">
                <h3>⚠️ Risk Disclaimer</h3>
                <p>
                    This analysis is for research purposes only. Predictions are based on historical patterns
                    and machine learning models, which have inherent limitations. Financial markets are
                    influenced by unpredictable factors. This report does not constitute investment advice.
                    Always conduct your own research and consult with a qualified financial advisor before
                    making any investment decisions.
                </p>
            </div>

            <footer style="margin-top: 40px; text-align: center; color: #7f8c8d;">
                <p>Powered by <a href="https://github.com/shiyu-coder/Kronos">Kronos</a>金融基础模型</p>
                <p>OpenClaw Skill - kronos-financial-analyzer</p>
            </footer>
        </body>
        </html>
        """

        return html

    def _format_prediction_table(self, predictions: List[Dict]) -> str:
        """格式化预测表格"""
        rows = ""
        for p in predictions:
            rows += f"""
            <tr>
                <td>Day {p['step']}</td>
                <td>${p['price']:.2f}</td>
                <td>${p['lower_bound']:.2f}</td>
                <td>${p['upper_bound']:.2f}</td>
                <td>{(p['price'] - predictions[0]['price']) / predictions[0]['price']:.2%}</td>
            </tr>
            """

        return f"""
        <table border="1" cellpadding="10">
            <tr><th>Day</th><th>Predicted Price</th><th>Lower Bound</th><th>Upper Bound</th><th>Return</th></tr>
            {rows}
        </table>
        """