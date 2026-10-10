"""
回测引擎

基于预测结果的策略回测
"""

import pandas as pd
import numpy as np
from typing import Dict, Any, List, Optional
import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class Trade:
    """单笔交易记录"""
    date: pd.Timestamp
    action: str  # BUY / SELL / HOLD
    price: float
    shares: float
    cash: float
    position_value: float
    pnl: Optional[float] = None
    commission: float = 0.0


class Backtester:
    """
    回测引擎

    支持的策略：
    1. simple_follow: 预测上涨则买入，预测下跌则卖出（全仓）
    2. threshold: 预测变化超过阈值才交易
    3. position_control: 带仓位管理（预测置信度决定仓位比例）
    """

    def __init__(
        self,
        initial_capital: float = 10000.0,
        commission: float = 0.001,
        slippage: float = 0.0005,
    ):
        self.initial_capital = initial_capital
        self.commission = commission  # 交易手续费
        self.slippage = slippage  # 滑点

    def run(
        self,
        symbol: str,
        predictions: List[Dict[str, Any]],
        historical_data: pd.DataFrame,
        strategy: str = "simple_follow",
        threshold: float = 0.02,
    ) -> Dict[str, Any]:
        """
        执行回测

        参数:
        - symbol: 资产代码
        - predictions: 预测结果列表，包含每个时间点的信号和置信度
        - historical_data: 历史数据（至少包含close列，索引为datetime）
        - strategy: 策略类型
        - threshold: 阈值（用于threshold策略）

        返回:
        - 回测结果字典
        """
        logger.info(f"开始回测: {symbol}, 策略={strategy}")

        # 对齐数据
        dates = historical_data.index
        prices = historical_data["close"].values

        # 初始化状态
        cash = self.initial_capital
        shares = 0.0
        equity_curve = []
        trades = []

        for i, date in enumerate(dates):
            # 获取当前价格
            if i >= len(prices):
                break
            price = prices[i]

            # 获取该日期的预测
            pred = self._get_prediction_for_date(date, predictions)

            if pred is None:
                # 没有预测，保持
                action = "HOLD"
            else:
                # 根据策略决定行动
                action = self._decide_action(pred, strategy, threshold)

            # 执行交易
            if action == "BUY" and cash > 0:
                # 买入（考虑滑点 + 手续费）
                exec_price = price * (1 + self.slippage)
                position_value = cash * (1 - self.commission)
                new_shares = position_value / exec_price
                cost = position_value
                cash -= cost
                shares += new_shares

                trade = Trade(
                    date=date,
                    action="BUY",
                    price=exec_price,
                    shares=new_shares,
                    cash=cash,
                    position_value=shares * price,
                    pnl=None,
                    commission=cost * self.commission,
                )
                trades.append(trade)

            elif action == "SELL" and shares > 0:
                # 卖出
                exec_price = price * (1 - self.slippage)
                revenue = shares * exec_price * (1 - self.commission)
                cash += revenue
                pnl = revenue - (shares * prices[max(0, i-1)])  # 简化计算
                shares = 0.0

                trade = Trade(
                    date=date,
                    action="SELL",
                    price=exec_price,
                    shares=shares,
                    cash=cash,
                    position_value=0,
                    pnl=pnl,
                    commission=revenue * self.commission,
                )
                trades.append(trade)

            else:
                # HOLD
                pass

            # 计算总资产
            position_value = shares * price
            equity = cash + position_value
            equity_curve.append({
                "date": date,
                "equity": equity,
                "cash": cash,
                "shares": shares,
                "price": price,
            })

        # 回测统计
        equity_df = pd.DataFrame(equity_curve).set_index("date")
        metrics = self._calculate_metrics(equity_df, trades)

        return {
            "initial_capital": self.initial_capital,
            "final_equity": float(equity_df["equity"].iloc[-1]),
            "total_return": float(equity_df["equity"].iloc[-1] / self.initial_capital - 1),
            "equity_curve": equity_df.reset_index().to_dict(orient="records"),
            "trades": [
                {
                    "date": t.date.isoformat(),
                    "action": t.action,
                    "price": t.price,
                    "shares": t.shares,
                    "pnl": t.pnl,
                    "commission": t.commission,
                }
                for t in trades
            ],
            "metrics": metrics,
        }

    def _get_prediction_for_date(
        self,
        date: pd.Timestamp,
        predictions: List[Dict[str, Any]],
    ) -> Optional[Dict[str, Any]]:
        """根据日期获取预测结果（简化匹配）"""
        # 假设predictions按时间顺序排列，且每个预测对应一个日期
        # 这里简单返回最新的预测
        if not predictions:
            return None

        # 简化：返回最后一个预测（实际应对应date）
        # TODO: 实现精确匹配
        return predictions[-1]

    def _decide_action(self, pred: Dict[str, Any], strategy: str, threshold: float) -> str:
        """根据策略决定交易动作"""
        expected_return = pred.get("expected_return", 0)
        confidence = pred.get("confidence", 0.5)

        if strategy == "simple_follow":
            if expected_return > 0:
                return "BUY"
            elif expected_return < 0:
                return "SELL"
            else:
                return "HOLD"

        elif strategy == "threshold":
            if expected_return > threshold and confidence > 0.6:
                return "BUY"
            elif expected_return < -threshold and confidence > 0.6:
                return "SELL"
            else:
                return "HOLD"

        elif strategy == "position_control":
            # 根据置信度调整仓位
            if expected_return > 0 and confidence > 0.7:
                return "BUY"  # 全仓
            elif expected_return > 0 and confidence > 0.5:
                return "BUY"  # 半仓（实际需要实现）
            elif expected_return < 0 and confidence > 0.7:
                return "SELL"
            else:
                return "HOLD"

        return "HOLD"

    def _calculate_metrics(self, equity_df: pd.DataFrame, trades: List[Trade]) -> Dict[str, float]:
        """计算回测指标"""
        # 收益率序列
        equity_df["returns"] = equity_df["equity"].pct_change().fillna(0)

        # 总收益率
        total_return = equity_df["equity"].iloc[-1] / equity_df["equity"].iloc[0] - 1

        # 年化收益率（假设日频）
        n_days = len(equity_df)
        annualized_return = (1 + total_return) ** (252 / n_days) - 1

        # 夏普比率（无风险利率=0简化）
        excess_returns = equity_df["returns"]
        if excess_returns.std() > 0:
            sharpe_ratio = excess_returns.mean() / excess_returns.std() * np.sqrt(252)
        else:
            sharpe_ratio = 0.0

        # 最大回撤
        running_max = equity_df["equity"].cummax()
        drawdown = (equity_df["equity"] - running_max) / running_max
        max_drawdown = drawdown.min()

        # 胜率
        if trades:
            winning_trades = sum(1 for t in trades if t.pnl and t.pnl > 0)
            win_rate = winning_trades / len(trades)
        else:
            win_rate = 0.0

        # 交易次数
        total_trades = len([t for t in trades if t.action in ["BUY", "SELL"]])

        return {
            "total_return": float(total_return),
            "annualized_return": float(annualized_return),
            "sharpe_ratio": float(sharpe_ratio),
            "max_drawdown": float(max_drawdown),
            "win_rate": float(win_rate),
            "total_trades": total_trades,
        }

    def run_multiple(
        self,
        symbol: str,
        predictions_list: List[List[Dict[str, Any]]],
        historical_data: pd.DataFrame,
        strategy: str = "simple_follow",
    ) -> Dict[str, Any]:
        """
        多次回测（用于Walk-forward分析）

        返回所有回测结果的统计汇总
        """
        results = []
        for predictions in predictions_list:
            result = self.run(symbol, predictions, historical_data, strategy)
            results.append(result)

        # 汇总统计
        returns = [r["total_return"] for r in results]
        sharpes = [r["metrics"]["sharpe_ratio"] for r in results]

        return {
            "individual_results": results,
            "average_return": float(np.mean(returns)),
            "std_return": float(np.std(returns)),
            "average_sharpe": float(np.mean(sharpes)),
            "win_rate_positive": float(np.mean([r > 0 for r in returns])),
        }