import numpy as np
import pandas as pd


def risk_report(close, periods=252):
    return ...


close = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")["close"]
print(risk_report(close))
