import pandas as pd
import plotly.graph_objects as go


def candles(df, start, end):
    return ...


df = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")
fig = candles(df, "2025-10-01", "2025-10-31")
