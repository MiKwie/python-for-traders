def check(t):
    import pandas as pd
    m = pd.DataFrame({"A": [0.10, -0.01], "B": [0.05, -0.02], "C": [0.20, 0.03]})
    t.call("top_weights", [m, 2], pd.DataFrame({"A": [0.5, 0.0], "B": [0.0, 0.0], "C": [0.5, 0.5]}), "Require both a top rank and positive momentum.")
    t.call("top_weights", [m, 1], pd.DataFrame({"A": [0.0, 0.0], "B": [0.0, 0.0], "C": [1.0, 1.0]}), "Use n for the rank and for the weight.")
