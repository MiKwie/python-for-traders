import pandas as pd


def strongest_pair(corr):
    names = list(corr.columns)
    best = -2
    pair = None
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            if corr.iloc[i, j] > best:
                best = corr.iloc[i, j]
                pair = (names[i], names[j])
    return pair


corr = pd.DataFrame(
    [[1.0, 0.7, 0.1], [0.7, 1.0, 0.2], [0.1, 0.2, 1.0]],
    index=["A", "B", "C"], columns=["A", "B", "C"],
)
print(strongest_pair(corr))
