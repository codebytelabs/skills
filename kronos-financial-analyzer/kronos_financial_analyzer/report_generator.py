"""
报告生成器 - 便捷接口
"""

from pathlib import Path
from typing import Optional, Dict

from .visualization.dashboard import DashboardGenerator
from .prediction.predictor import PredictionResult


class ReportGenerator:
    """
    简化报告生成接口

    使用示例:
        gen = ReportGenerator(format="html")
        gen.create(predictions=result, backtest_results=bt_result)
    """

    def __init__(
        self,
        format: str = "html",
        include_charts: bool = True,
        include_metrics: bool = True,
        theme: str = "light",
    ):
        self.format = format
        self.include_charts = include_charts
        self.include_metrics = include_metrics
        self.theme = theme

        self.dashboard = DashboardGenerator()

    def create(
        self,
        predictions,
        backtest_results: Optional[dict] = None,
        historical_df=None,
        symbol: str = "Unknown",
        output_path: Optional[Path] = None,
    ) -> Path:
        """
        生成报告

        参数:
        - predictions: PredictionResult 或包含预测数据的字典
        - backtest_results: 回测结果（可选）
        - historical_df: 历史数据（用于图表）
        - symbol: 资产代码
        - output_path: 输出路径（默认自动生成）

        返回:
        - 生成的文件路径
        """
        # 标准化predictions格式
        if hasattr(predictions, "to_dict"):
            pred_dict = predictions.to_dict()
        else:
            pred_dict = predictions

        if output_path is None:
            from datetime import datetime
            filename = f"{symbol}_report_{datetime.now().strftime('%Y%m%d')}.{self.format}"
            output_path = Path("./reports") / filename

        return self.dashboard.generate(
            symbol=symbol,
            prediction_result=pred_dict,
            backtest_result=backtest_results,
            historical_df=historical_df,
            output_path=output_path,
        )