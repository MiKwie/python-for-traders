import pandas as pd


def simulate_short(bars, stop, target):
    # Loop over bars.itertuples()
    return ...


bars = pd.DataFrame({
    "open": [100.0, 99.0], "high": [102.0, 100.0],
    "low": [98.0, 89.0], "close": [99.0, 90.0],
})
print(simulate_short(bars, stop=105, target=90))
