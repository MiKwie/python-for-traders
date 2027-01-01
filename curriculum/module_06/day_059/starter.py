import pandas as pd


def strongest_pair(corr):
    return ...


corr = pd.DataFrame(
    [[1.0, 0.7, 0.1], [0.7, 1.0, 0.2], [0.1, 0.2, 1.0]],
    index=["A", "B", "C"], columns=["A", "B", "C"],
)
print(strongest_pair(corr))
