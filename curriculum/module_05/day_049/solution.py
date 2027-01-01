import pandas as pd


def crossed_below(series, level):
    return (series < level) & (series.shift(1) >= level)


print(crossed_below(pd.Series([35, 29, 28, 31, 25]), 30))
