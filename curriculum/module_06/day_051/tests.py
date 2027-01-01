def check(t):
    import pandas as pd
    close = pd.read_csv("data/gold.csv")["close"]
    ax = t.get("ax")
    t.true(len(ax.lines) == 1, "Draw one line with `ax.plot(...)`.", "One line drawn")
    t.true(list(ax.lines[0].get_ydata()) == close.tolist(), "The line should show the gold closes.", "The line shows the gold closes")
    t.true(ax.get_title() == "Gold futures", "Set the title to `Gold futures`.", "Title is correct")
    t.true(ax.get_ylabel() == "USD per ounce", "Set the y-label to `USD per ounce`.", "Y-label is correct")
