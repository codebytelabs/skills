"""
自然语言命令解析

支持口语化指令的解析，如：
- “预测 BTC 未来 5 天的走势”
- “帮我批量分析 BTC、ETH 和 SOL，生成图表并提醒我”
"""

import re
from typing import Dict, List


def parse_predict_command(text: str) -> Dict:
    """
    Parse natural language prediction request.

    Returns dict with:
        action: "predict" | "batch"
        assets: list of dicts {symbol, days}  (for batch)
        symbol: str (for single)
        days: int
        chart: bool
        notify: bool
    """
    text = text.lower().strip()

    # Detect batch request
    batch_keywords = ["批量", "批量分析", "多个", "一起", "batch", "multiple", "批量预测"]
    is_batch = any(kw in text for kw in batch_keywords)

    # Symbol mapping (中英对照)
    symbol_map = {
        'btc': 'BTC/USDT',
        'bitcoin': 'BTC/USDT',
        '比特币': 'BTC/USDT',
        'eth': 'ETH/USDT',
        'ethereum': 'ETH/USDT',
        '以太坊': 'ETH/USDT',
        'sol': 'SOL/USDT',
        'solana': 'SOL/USDT',
        '索拉纳': 'SOL/USDT',
        'doge': 'DOGE/USDT',
        '狗狗币': 'DOGE/USDT',
        'bnb': 'BNB/USDT'
    }

    found_symbols = []
    for key, val in symbol_map.items():
        if key in text:
            found_symbols.append(val)

    # If no mapped symbol, try to extract A-share code (6-digit number)
    if not found_symbols:
        code_match = re.search(r'\b(\d{6})\b', text)
        if code_match:
            found_symbols.append(code_match.group(1))

    # Extract number of days (支持 "5天", "5 天", "5日")
    days_match = re.search(r'(\d+)\s*[天日]', text)
    days = int(days_match.group(1)) if days_match else 10

    # Hours mode? (支持 "6小时", "6 小时")
    hours_match = re.search(r'(\d+)\s*小时', text)
    hours = int(hours_match.group(1)) if hours_match else None

    # Chart request
    chart_keywords = ['图表', '图', 'chart', 'plot', '可视化']
    chart = any(kw in text for kw in chart_keywords)

    # Notify request
    notify_keywords = ['提醒', '通知', '提醒我', '通知我', '提醒']
    notify = any(kw in text for kw in notify_keywords)

    # Determine mode: if hours given, use hourly; else daily
    if hours:
        days = None
        hours_val = hours
    else:
        hours_val = None

    if is_batch and found_symbols:
        return {
            "action": "batch",
            "assets": [{"symbol": sym, "days": days if not hours_val else None} for sym in found_symbols],
            "chart": chart,
            "notify": notify
        }
    elif found_symbols:
        return {
            "action": "predict",
            "symbol": found_symbols[0],
            "days": days if not hours_val else None,
            "hours": hours_val,
            "chart": chart,
            "notify": notify
        }
    else:
        return {"action": "unknown", "text": text, "hint": "请指定资产，例如：预测 BTC 未来 5 天走势"}
