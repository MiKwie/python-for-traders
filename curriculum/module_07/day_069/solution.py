import pandas as pd


def has_lookahead(strategy, df, cut):
    full = strategy(df).iloc[:cut]
    short = strategy(df.iloc[:cut])
    return not full.equals(short)


def honest(df):
    return (df["close"] > df["close"].rolling(3).mean()).astype(int)


def cheating(df):
    return (df["close"].shift(-1) > df["close"]).astype(int)


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
print(has_lookahead(honest, df, 300))
print(has_lookahead(cheating, df, 300))
