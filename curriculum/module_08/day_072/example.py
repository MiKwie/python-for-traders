import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
signal = (df["close"].rolling(20).mean() > df["close"].rolling(50).mean()).astype(int)

cash = 100_000.0
shares = 0
wanted = 0
values = []

for day, open_, close, sig in zip(df.index, df["open"], df["close"], signal):
    if wanted == 1 and shares == 0:
        shares = int(cash // open_)
        cash -= shares * open_
    elif wanted == 0 and shares > 0:
        cash += shares * open_
        shares = 0
    values.append(cash + shares * close)
    wanted = sig

equity = pd.Series(values, index=df.index)
print(f"Final value: {equity.iloc[-1]:,.2f}")
print(f"Shares held: {shares}, cash: {cash:,.2f}")
print(f"Lowest value: {equity.min():,.2f}")
