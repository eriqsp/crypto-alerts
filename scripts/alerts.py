import requests


def main():
    symbols = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]
    windows = {1: 5.0, 5: 10.0, 10: 10.0}  # dict containing windows and price thresholds
    print_space = False
    for s in symbols:
        for window, threshold in windows.items():
            print_space = check_crypto_change(s, days=window, threshold=threshold)
        if print_space:
            print()


def check_crypto_change(symbol: str, days: int = 5, threshold: float = 5.0):
    change_pct = get_price_change(symbol, days)
    name = symbol.replace("USDT", "")
    check = False

    # buy alerts
    if change_pct <= -threshold:
        print(f"STRONG BUY: {name} is down {abs(change_pct):.2f}% in the last {days} day(s)!")
        check = True
    if -threshold < change_pct <= -threshold / 2:
        print(f"BUY: {name} is down {abs(change_pct):.2f}% in the last {days} day(s)!")
        check = True

    # sell alerts
    if days > 1:
        if change_pct >= threshold:
            print(f"STRONG SELL: {name} is up {abs(change_pct):.2f}% in the last {days} day(s)!")
            check = True
        if threshold / 2 <= change_pct < threshold:
            print(f"SELL: {name} is up {abs(change_pct):.2f}% in the last {days} day(s)!")
            check = True

    return check


def get_price_change(symbol: str, days: int = 5):
    """
    Calculate percentage change in price over the last N days using Binance daily candles
    """
    url = f"https://api.binance.com/api/v3/klines"
    params = {"symbol": symbol, "interval": "1d", "limit": days + 1}
    r = requests.get(url, params=params, timeout=10)
    data = r.json()

    if not data or len(data) < 2:
        raise ValueError(f"Not enough data returned for {symbol}")

    old_close = float(data[0][4])
    new_close = float(data[-1][4])

    pct_change = ((new_close - old_close) / old_close) * 100
    return round(pct_change, 2)


if __name__ == "__main__":
    main()
