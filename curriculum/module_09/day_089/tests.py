def check(t):
    t.true(getattr(t.get("win_rate"), "__module__", "") == "metrics", "Define `win_rate` inside metrics.py and import it from there.", "Function comes from the metrics module")
    t.var("result", 0.5, "Two of the four trades are winners.")
    t.call("win_rate", [[1, 2, -1, 0]], 0.5, "Zero is not a win.")
    t.call("win_rate", [[]], 0.0, "Handle an empty list.")
