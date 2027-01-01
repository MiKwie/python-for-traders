import numpy as np
import pandas as pd


def risk_report(close, periods=252):
    returns = close.pct_change().dropna()
    cagr = (close.iloc[-1] / close.iloc[0]) ** (periods / len(returns)) - 1
    vol = returns.std() * np.sqrt(periods)
    max_dd = (close / close.cummax() - 1).min()
    return {"cagr": cagr, "vol": vol, "max_dd": max_dd, "ratio": cagr / vol}


close = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")["close"]
print(risk_report(close))
