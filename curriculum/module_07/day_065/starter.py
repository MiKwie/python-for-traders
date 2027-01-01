import pandas as pd


def top_weights(momentum, n):
    return ...


momentum = pd.DataFrame({"A": [0.10, -0.01], "B": [0.05, -0.02], "C": [0.20, 0.03]})
print(top_weights(momentum, 2))
