def check(t):
    import pandas as pd
    fig = t.get("two_panel")(pd.Series([100.0, 120.0, 90.0]), "TEST")
    t.true(fig is not None and fig is not ..., "Return the figure.", "Figure returned")
    axes = fig.axes
    t.true(len(axes) == 2, "The figure should have two panels.", "Two panels")
    t.true(axes[0].get_title() == "TEST", "Use the `title` parameter on the top panel.", "Title is correct")
    t.true(len(axes[0].lines) == 1 and list(axes[0].lines[0].get_ydata()) == [100, 120, 90], "Plot the close on the top panel.", "Close plotted")
    t.true(len(axes[1].lines) == 1, "Plot the drawdown on the lower panel with `plot`.", "Drawdown plotted")
    t.true(abs(float(axes[1].lines[0].get_ydata()[-1]) + 25) < 1e-6, "The drawdown should be in percent: -25 for a fall from 120 to 90.", "Drawdown is in percent")
