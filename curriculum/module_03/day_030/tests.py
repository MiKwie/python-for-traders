def check(t):
    import pandas as pd
    dates = pd.to_datetime(["2025-01-03", "2025-01-02", "2025-01-02", "2025-01-06"])
    messy = pd.DataFrame({"close": [102.0, 101.0, 999.0, None], "volume": [None, 5.0, 6.0, 7.0]}, index=dates)
    good = pd.DataFrame({"close": [101.0, 102.0], "volume": [5.0, None]}, index=pd.to_datetime(["2025-01-02", "2025-01-03"]))
    t.call("clean_prices", [messy], good, "Sort, keep the first of each date, and only drop rows with no close.")
    real = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    t.call("clean_prices", [real], real, "Clean data should pass through unchanged.")
