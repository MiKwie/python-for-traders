import numpy as np
import pandas as pd


def volume_colors(df):
    change = df["close"].diff()
    return np.select([change > 0, change < 0], ["green", "red"], default="gray")


sample = pd.DataFrame({"close": [10.0, 11.0, 11.0, 9.0]})
print(volume_colors(sample))
