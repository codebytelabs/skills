#!/usr/bin/env python
"""短期预测 ETH/USDT 未来5天"""

from kronos_financial_analyzer.prediction.engine import PredictionEngine

def main():
    engine = PredictionEngine()
    print("预测 ETH/USDT 未来5天走势...")
    res = engine.predict('ETH/USDT', horizon=5)

    if 'error' in res:
        print(f"Error: {res['error']}")
        return

    print(f"\n=== ETH/USDT 5-day Forecast ===")
    print(f"Current Price: ${res['current_price']:.2f}")
    print(f"Signal: {res['signal']}")
    print(f"Expected Return: {res['expected_return']:.2%}")
    print(f"Confidence: {res['confidence']:.2%}")
    print("\nForecast:")
    for p in res['forecast']:
        print(f"  Day {p['step']}: ${p['price']:.2f} (CI: ${p['lower_bound']:.2f} - ${p['upper_bound']:.2f})")

    if 'html_report' in res:
        print(f"\nDetailed HTML report: {res['html_report']}")
    else:
        print("\n(使用 batch_predict 可生成交互式HTML报告)")

if __name__ == '__main__':
    main()
