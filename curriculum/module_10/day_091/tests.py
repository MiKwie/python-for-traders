def check(t):
    import pandas as pd
    want = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    t.call("load_prices", ["data/aapl.csv"], want, "Use the date column as a parsed index.")
    with open("check_load.csv", "w") as file:
        file.write("date,close\n2025-01-03,2\n2025-01-02,1\n2025-01-02,9\n")
    good = pd.DataFrame({"close": [1, 2]}, index=pd.to_datetime(["2025-01-02", "2025-01-03"]))
    t.call("load_prices", ["check_load.csv"], good, "Sort by date and keep the first of each duplicate.")
    with open("check_bad.csv", "w") as file:
        file.write("date,price\n2025-01-02,1\n")
    t.raises("load_prices", ["check_bad.csv"], ValueError, "Raise a ValueError when the close column is missing.")
