import numpy as np
import pandas as pd


def rsi(close, period=14):
    change = close.diff()
    gain = change.clip(lower=0).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    loss = -change.clip(upper=0).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    return 100 - 100 / (1 + gain / loss)


rows = []
for name in ["aapl", "sp500", "gold", "btcusd"]:
    close = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")["close"]
    rows.append({
        "market": name,
        "close": close.iloc[-1],
        "vs_sma50": close.iloc[-1] / close.rolling(50).mean().iloc[-1] - 1,
        "rsi": rsi(close).iloc[-1],
        "mom_60": close.pct_change(60).iloc[-1],
    })

board = pd.DataFrame(rows).set_index("market")
board["trend"] = np.where(board["vs_sma50"] > 0, "UP", "DOWN")
print(board.round(3))
