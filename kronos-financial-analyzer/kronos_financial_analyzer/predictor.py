"""
批量分析器 - 简化版BatchAnalyzer

提供给外部使用的便捷接口
"""

from datetime import datetime, timedelta
from typing import List, Dict, Any

# 使用相对导入，避免包初始化循环
from .data.fetcher import DataFetcher
from .prediction.predictor import FinancialPredictor
from .prediction.backtest import Backtester


class BatchAnalyzer:
    """
    批量资产分析器

    支持：
    - 批量预测
    - 波动率排名
    - 相关性矩阵
    - 表现对比
    """

    def __init__(self, model_name: str = "kronos-small"):
        self.fetcher = DataFetcher()
        self.predictor = FinancialPredictor(model_name=model_name)
        self.backtester = Backtester()

    def analyze(
        self,
        symbols: List[str],
        analysis_type: str = "all",
        start_date: str = None,
        end_date: str = None,
        model_name: str = "kronos-small",
    ) -> Dict[str, Any]:
        """
        批量分析

        参数:
        - symbols: 资产代码列表
        - analysis_type: "volatility" / "correlation" / "performance" / "all"
        - start_date, end_date: 时间范围
        - model_name: 使用的Kronos模型

        返回:
        - 包含分析结果的字典
        """
        # 默认时间范围
        if end_date is None:
            end_date = datetime.now().strftime("%Y-%m-%d")
        if start_date is None:
            start_dt = datetime.now() - timedelta(days=365)
            start_date = start_dt.strftime("%Y-%m-%d")

        results = []
        price_data = {}  # 用于计算相关性

        # 逐个资产处理
        for symbol in symbols:
            try:
                print(f"分析 {symbol}...")

                # 获取数据
                df = self.fetcher.fetch_ohlcv(symbol, start_date, end_date)
                price_data[symbol] = df["close"]

                # 预测
                pred = self.predictor.predict_from_dataframe(df, horizon=10)

                # 回测简单验证
                bt = self.backtester.run(
                    symbol=symbol,
                    predictions=[pred.to_dict()],
                    historical_data=df.iloc[:-10],
                    strategy="simple_follow",
                )

                result = {
                    "symbol": symbol,
                    "current_price": float(df["close"].iloc[-1]),
                    "expected_return": float(pred.expected_return),
                    "signal": pred.signal,
                    "confidence": float(pred.confidence),
                    "annualized_volatility": self._calculate_volatility(df),
                    "predicted_volatility": self._predict_volatility(pred, df),
                    "risk_level": self._classify_risk(pred.expected_return, pred.confidence),
                    "backtest_sharpe": float(bt["metrics"]["sharpe_ratio"]),
                }
                results.append(result)

            except Exception as e:
                print(f"  错误: {e}")
                continue

        # 构建返回结果
        output = {"results": results}

        if analysis_type in ["correlation", "all"] and len(price_data) > 1:
            corr_matrix = pd.DataFrame(price_data).corr()
            output["correlation_matrix"] = corr_matrix.to_dict()

        if analysis_type == "volatility":
            # 按波动率排序
            results.sort(key=lambda x: x["annualized_volatility"], reverse=True)
            output["results"] = results

        if analysis_type == "performance":
            # 按预期收益排序
            results.sort(key=lambda x: x["expected_return"], reverse=True)
            output["results"] = results

        return output

    def _calculate_volatility(self, df: pd.DataFrame, period: int = 20) -> float:
        """计算年化波动率"""
        returns = df["close"].pct_change().dropna()
        return float(returns.rolling(period).std().iloc[-1] * np.sqrt(252))

    def _predict_volatility(self, pred, df: pd.DataFrame) -> float:
        """基于预测结果估计未来波动率"""
        historical_vol = self._calculate_volatility(df)
        # 简化：用置信度的倒数调整
        return float(historical_vol / pred.confidence)

    def _classify_risk(self, expected_return: float, confidence: float) -> str:
        """风险等级分类"""
        if abs(expected_return) > 0.1 and confidence > 0.7:
            return "HIGH"
        elif abs(expected_return) > 0.05 or confidence > 0.6:
            return "MEDIUM"
        else:
            return "LOW"