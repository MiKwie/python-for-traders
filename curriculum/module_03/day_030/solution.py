import pandas as pd


def clean_prices(df):
    df = df.sort_index()
    df = df[~df.index.duplicated()]
    return df.dropna(subset=["close"])


messy = pd.DataFrame(
    {"close": [102.0, 101.0, 101.0, None]},
    index=pd.to_datetime(["2025-01-03", "2025-01-02", "2025-01-02", "2025-01-06"]),
)
print(clean_prices(messy))
