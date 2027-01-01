import pandas as pd


def choose_and_test(results, split):
    return ...


dates = pd.date_range("2025-01-01", periods=4)
results = pd.DataFrame({"A": [0.02, 0.01, -0.01, -0.02], "B": [0.0, 0.01, 0.01, 0.01]}, index=dates)
print(choose_and_test(results, "2025-01-02"))
