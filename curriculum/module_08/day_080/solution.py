import pandas as pd


def full_backtest(close, signal, bps=5):
    position = signal.shift(1).fillna(0)
    returns = close.pct_change().fillna(0)
    turnover = position.diff().abs().fillna(0)
    costs = turnover * bps / 10_000
    equity = (1 + position * returns - costs).cumprod()
    return {
        "total_return": equity.iloc[-1] - 1,
        "max_drawdown": (equity / equity.cummax() - 1).min(),
        "trades": turnover.sum(),
        "costs": costs.sum(),
    }


close = pd.Series([100.0, 110.0, 99.0, 99.0])
signal = pd.Series([1, 1, 0, 0])
print(full_backtest(close, signal, bps=100))
