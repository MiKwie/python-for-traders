import pandas as pd

close = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]
signal = (close > close.rolling(100).mean()).astype(int)

position = signal.shift(1).fillna(0)
returns = close.pct_change().fillna(0)
strategy = position * returns

table = pd.DataFrame({"close": close, "signal": signal, "position": position, "strategy": strategy})
change_days = signal.diff().abs() == 1
first = table.index.get_loc(table.index[change_days][0])
print(table.iloc[first - 1:first + 3].round(4))

print(f"Strategy: {(1 + strategy).prod() - 1:.1%}")
print(f"Buy and hold: {(1 + returns).prod() - 1:.1%}")
print(f"Time in market: {position.mean():.0%}")
