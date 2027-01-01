import pandas as pd


def equity_table(close, signal, bps):
    position = signal.shift(1).fillna(0)
    returns = close.pct_change().fillna(0)
    turnover = position.diff().abs().fillna(0)
    gross = position * returns
    net = gross - turnover * bps / 10_000
    table = pd.DataFrame({"gross": gross, "net": net, "hold": returns})
    return (1 + table).cumprod()


close = pd.Series([100.0, 110.0, 121.0, 121.0])
signal = pd.Series([1, 0, 0, 0])
print(equity_table(close, signal, 100))
