"""
可视化工具

使用Plotly生成交互式图表
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Optional, List, Dict, Any
from pathlib import Path


class KronosPlotter:
    """
    Kronos结果可视化

    提供的图表：
    1. 价格预测 + 置信区间
    2. 技术指标叠加
    3. 回测资金曲线
    4. 交易信号标记
    5. 多资产对比
    """

    def __init__(self, theme: str = "light"):
        self.theme = theme
        self.template = "plotly_white" if theme == "light" else "plotly_dark"

    def plot_forecast(
        self,
        historical_df: pd.DataFrame,
        predictions: List[Dict[str, Any]],
        title: str = "Price Forecast",
        save_path: Optional[Path] = None,
        show_indicators: bool = False,
    ) -> go.Figure:
        """
        绘制预测图表

        参数:
        - historical_df: 历史数据
        - predictions: 预测结果列表
        - title: 图表标题
        - save_path: 保存路径（可选）
        - show_indicators: 是否显示技术指标
        """
        fig = make_subplots(
            rows=3 if show_indicators else 2,
            cols=1,
            shared_xaxes=True,
            vertical_spacing=0.03,
            row_heights=[0.6, 0.2, 0.2] if show_indicators else [0.7, 0.3],
        )

        # 1. 价格K线 + 预测
        self._add_price_traces(fig, historical_df, predictions, row=1)

        # 2. 成交量
        self._add_volume_trace(fig, historical_df, row=2)

        # 3. 技术指标（可选）
        if show_indicators:
            self._add_indicator_traces(fig, historical_df, row=3)

        # 布局
        fig.update_layout(
            title=dict(text=title, x=0.5),
            template=self.template,
            hovermode="x unified",
            xaxis_rangeslider_visible=False,
            height=900 if show_indicators else 700,
            showlegend=True,
        )

        fig.update_yaxes(title_text="Price", row=1, col=1)
        fig.update_yaxes(title_text="Volume", row=2, col=1)
        if show_indicators:
            fig.update_yaxes(title_text="Indicators", row=3, col=1)

        if save_path:
            fig.write_html(str(save_path))

        return fig

    def _add_price_traces(
        self,
        fig: go.Figure,
        df: pd.DataFrame,
        predictions: List[Dict],
        row: int = 1,
    ):
        """添加价格和预测轨迹"""
        dates = df.index

        # 历史K线（简化：用line代替candlestick）
        fig.add_trace(
            go.Scatter(
                x=dates,
                y=df["close"],
                mode="lines",
                name="Historical Close",
                line=dict(color="blue", width=1),
            ),
            row=row, col=1
        )

        # 预测区间
        if predictions:
            pred_dates = pd.date_range(
                start=dates[-1] + pd.Timedelta(days=1),
                periods=len(predictions),
                freq="D"
            )

            lower = [p["lower_bound"] for p in predictions]
            upper = [p["upper_bound"] for p in predictions]
            point = [p["price"] for p in predictions]

            # 置信区间
            fig.add_trace(
                go.Scatter(
                    x=pred_dates.tolist() + pred_dates.tolist()[::-1],
                    y=upper + lower[::-1],
                    fill="toself",
                    fillcolor="rgba(0,100,80,0.2)",
                    line=dict(color="rgba(255,255,255,0)"),
                    name="Confidence Interval",
                    showlegend=True,
                ),
                row=row, col=1
            )

            # 预测点
            fig.add_trace(
                go.Scatter(
                    x=pred_dates,
                    y=point,
                    mode="lines+markers",
                    name="Forecast",
                    line=dict(color="red", width=2, dash="dash"),
                    marker=dict(size=6),
                ),
                row=row, col=1
            )

            # 标记当前价格
            fig.add_hline(
                y=df["close"].iloc[-1],
                line_dash="dot",
                line_color="green",
                annotation_text="Current",
                row=row, col=1
            )

    def _add_volume_trace(self, fig: go.Figure, df: pd.DataFrame, row: int = 2):
        """添加成交量"""
        colors = ["red" if df["close"].iloc[i] < df["close"].iloc[i-1] else "green"
                  for i in range(1, len(df))]
        colors.insert(0, "green")

        fig.add_trace(
            go.Bar(
                x=df.index,
                y=df["volume"],
                name="Volume",
                marker_color=colors,
                opacity=0.6,
            ),
            row=row, col=1
        )

    def _add_indicator_traces(self, fig: go.Figure, df: pd.DataFrame, row: int = 3):
        """添加技术指标"""
        if "RSI_14" in df.columns:
            fig.add_trace(
                go.Scatter(x=df.index, y=df["RSI_14"], name="RSI", line=dict(color="purple")),
                row=row, col=1
            )
            # RSI超买超卖线
            fig.add_hline(y=70, line_dash="dash", line_color="red", row=row, col=1)
            fig.add_hline(y=30, line_dash="dash", line_color="green", row=row, col=1)

        if "MACD_line" in df.columns:
            fig.add_trace(
                go.Scatter(x=df.index, y=df["MACD_line"], name="MACD", line=dict(color="blue")),
                row=row, col=1
            )
            if "MACD_signal" in df.columns:
                fig.add_trace(
                    go.Scatter(x=df.index, y=df["MACD_signal"], name="Signal", line=dict(color="orange")),
                    row=row, col=1
                )

    def plot_equity_curve(
        self,
        equity_df: pd.DataFrame,
        title: str = "Backtest Equity Curve",
        save_path: Optional[Path] = None,
    ) -> go.Figure:
        """绘制回测资金曲线"""
        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=equity_df["date"],
                y=equity_df["equity"],
                mode="lines",
                name="Portfolio Value",
                line=dict(color="green", width=2),
            )
        )

        # 标记交易点
        trades = equity_df[equity_df["shares"].diff() != 0]
        buy_signals = trades[trades["shares"] > 0]
        sell_signals = trades[trades["shares"] < 0]

        if not buy_signals.empty:
            fig.add_trace(
                go.Scatter(
                    x=buy_signals["date"],
                    y=buy_signals["equity"],
                    mode="markers",
                    name="Buy",
                    marker=dict(symbol="triangle-up", size=10, color="green"),
                )
            )

        if not sell_signals.empty:
            fig.add_trace(
                go.Scatter(
                    x=sell_signals["date"],
                    y=sell_signals["equity"],
                    mode="markers",
                    name="Sell",
                    marker=dict(symbol="triangle-down", size=10, color="red"),
                )
            )

        fig.update_layout(
            title=dict(text=title, x=0.5),
            template=self.template,
            xaxis_title="Date",
            yaxis_title="Equity ($)",
            hovermode="x unified",
        )

        if save_path:
            fig.write_html(str(save_path))

        return fig

    def plot_comparison(
        self,
        results_list: List[Dict[str, Any]],
        symbols: List[str],
        metric: str = "total_return",
        title: str = "Asset Comparison",
    ) -> go.Figure:
        """绘制多资产对比图"""
        values = [r.get("metrics", {}).get(metric, 0) for r in results_list]

        fig = go.Figure([
            go.Bar(x=symbols, y=values, text=[f"{v:.2%}" for v in values], textposition="auto")
        ])

        fig.update_layout(
            title=dict(text=title, x=0.5),
            template=self.template,
            yaxis_title=metric.replace("_", " ").title(),
        )

        return fig