import pandas as pd


def find_problems(df, max_move=0.25):
    problems = []
    if (df["high"] < df["low"]).any():
        problems.append("high below low")
    if (df["close"] <= 0).any():
        problems.append("non-positive close")
    if (df["close"].pct_change().abs() > max_move).any():
        problems.append("suspicious move")
    return problems


bad = pd.DataFrame({"high": [101.0, 99.0], "low": [99.0, 100.0], "close": [100.0, 150.0]})
print(find_problems(bad))
