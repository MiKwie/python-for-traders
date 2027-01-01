import pandas as pd


def find_problems(df, max_move=0.25):
    problems = []
    # Add one check at a time
    return problems


bad = pd.DataFrame({"high": [101.0, 99.0], "low": [99.0, 100.0], "close": [100.0, 150.0]})
print(find_problems(bad))
