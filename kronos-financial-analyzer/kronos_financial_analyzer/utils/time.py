"""
时间工具函数
"""

from datetime import datetime, timedelta
from typing import Union, Optional
import pandas as pd


def parse_date(date_str: Union[str, datetime]) -> datetime:
    """解析日期字符串"""
    if isinstance(date_str, datetime):
        return date_str
    for fmt in ["%Y-%m-%d", "%Y/%m/%d", "%Y%m%d"]:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    raise ValueError(f"无法解析日期: {date_str}")


def is_trading_day(date: datetime, market: str = "stock") -> bool:
    """
    判断是否为交易日（简化版）

    注意：真实场景应使用pandas_market_calendars
    """
    # 周末不是交易日
    if date.weekday() >= 5:
        return False

    # TODO: 节假日判断
    # 可以集成pandas_market_calendars库

    return True


def get_next_trading_day(date: datetime, n: int = 1) -> datetime:
    """获取下N个交易日"""
    current = date
    count = 0
    while count < n:
        current += timedelta(days=1)
        if is_trading_day(current):
            count += 1
    return current


def date_range(start: Union[str, datetime], end: Union[str, datetime]) -> pd.DatetimeIndex:
    """生成交易日序列"""
    start_dt = parse_date(start)
    end_dt = parse_date(end)

    dates = pd.date_range(start=start_dt, end=end_dt, freq="B")  # Business days
    return dates