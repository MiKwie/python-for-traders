def check(t):
    import pandas as pd
    def m(values, names):
        return pd.DataFrame(values, index=names, columns=names)
    t.call("strongest_pair", [m([[1, .7, .1], [.7, 1, .2], [.1, .2, 1]], list("ABC"))], ("A", "B"), "Skip the diagonal.")
    t.call("strongest_pair", [m([[1, -.5, -.9], [-.5, 1, -.1], [-.9, -.1, 1]], list("XYZ"))], ("Y", "Z"), "All correlations may be negative. Start the best value below -1.")
