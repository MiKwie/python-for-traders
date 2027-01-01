def check(t):
    import pandas as pd
    p = pd.DataFrame({"X": [10.0, 11.0], "Y": [4.0, 5.0], "Z": [2.0, 1.0]})
    ax = t.get("plot_rebased")(p)
    t.true(ax is not None and ax is not ..., "Return `ax` from the function.", "`ax` is returned")
    t.true(len(ax.lines) == 3, f"There should be one line per column. I found {len(ax.lines)} for 3 columns.", "One line per column")
    ends = {line.get_label(): round(float(line.get_ydata()[-1]), 6) for line in ax.lines}
    t.true(ends == {"X": 110.0, "Y": 125.0, "Z": 50.0}, "Each line should be rebased to 100 and labelled with its column name.", "Lines are rebased and labelled")
    t.true(ax.get_legend() is not None, "Add a legend with `ax.legend()`.", "Legend added")
