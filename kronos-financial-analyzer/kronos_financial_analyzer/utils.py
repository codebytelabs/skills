"""
通用工具函数
"""

from typing import Dict, Any


def format_summary(data: Dict[str, Any], verbose: bool = True) -> str:
    """
    格式化预测结果为人类可读的文本

    参数:
        data: 预测结果字典（来自engine.predict）
        verbose: 是否显示详细预测路径

    返回:
        str: 格式化文本
    """
    if 'error' in data:
        return f"ERROR: {data['error']}"

    lines = []
    lines.append(f"{data['symbol']} 预测")
    lines.append(f"当前价格: ${data['current_price']:.2f}")
    lines.append(f"信号: {data['signal']}")
    lines.append(f"置信度: {data['confidence']:.1%}")

    if data['forecast']:
        horizon = data['forecast'][-1]['step']
        final_price = data['forecast'][-1]['price']
        total_ret = (final_price / data['current_price']) - 1
        unit = data.get('unit', 'd')
        unit_label = "小时" if unit == 'h' else "天"
        lines.append(f"预期{horizon}{unit_label}收益: {total_ret:+.2%}")

        if verbose:
            lines.append("\n预测路径（含95%置信区间）:")
            for f in data['forecast']:
                label = "h" if unit == 'h' else "d"
                lower = f.get('lower_bound', f['price'] * 0.9)
                upper = f.get('upper_bound', f['price'] * 1.1)
                lines.append(f"  {f['step']}{label}: ${f['price']:.2f} [{lower:.2f} - {upper:.2f}]")

    lines.append(f"\n建议: {'买入' if data['signal']=='BUY' else '卖出' if data['signal']=='SELL' else '持有'}")
    return "\n".join(lines)
