import pandas as pd


def drawdown_stats(returns, periods):
    equity = (1 + returns).cumprod()
    peak = equity.cummax().clip(lower=1)
    max_dd = (equity / peak - 1).min()
    cagr = equity.iloc[-1] ** (periods / len(returns)) - 1
    return cagr, max_dd, cagr / abs(max_dd)


for name, periods in [("sp500", 252), ("gold", 252), ("btcusd", 365)]:
    close = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")["close"]
    returns = close.pct_change().dropna()
    signal = (close > close.rolling(100).mean()).astype(int)
    strategy = signal.shift(1).fillna(0).loc[returns.index] * returns

    for label, series in [("hold", returns), ("trend", strategy)]:
        cagr, max_dd, calmar = drawdown_stats(series, periods)
        print(f"{name:7}{label:6} CAGR {cagr:6.1%}  max DD {max_dd:6.1%}  Calmar {calmar:.2f}")
