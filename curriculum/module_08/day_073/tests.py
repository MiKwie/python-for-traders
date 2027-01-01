def check(t):
    import pandas as pd
    c, s = pd.Series([100.0, 110.0, 121.0, 108.9]), pd.Series([1, 1, 0, 0])
    t.call("delay_test", [c, s, [1, 2]], {1: 0.21, 2: -0.01}, "Shift the signal by each delay and compound the returns.")
    t.call("delay_test", [c, s, [3]], {3: -0.10})
