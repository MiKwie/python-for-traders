import pandas as pd


def sma(close, window=20):
    return close.rolling(window).mean()


def momentum(close, window=20):
    return close.pct_change(window)


def volatility(close, window=20):
    return close.pct_change().rolling(window).std()


indicators = {"sma": sma, "momentum": momentum, "volatility": volatility}

for market in ["aapl", "gold"]:
    df = pd.read_csv(f"data/{market}.csv", parse_dates=["date"], index_col="date")
    features = df[["close"]].copy()
    for name, function in indicators.items():
        features[name] = function(df["close"])
    print(market.upper())
    print(features.tail(2).round(4))
