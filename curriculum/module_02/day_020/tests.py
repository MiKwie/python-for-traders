def check(t):
    t.call("summarise", [[200, -100, 50, -50]],
           {"trades": 4, "total": 100, "win_rate": 0.5, "expectancy": 25.0, "worst": -100})
    t.call("summarise", [[-10]], {"trades": 1, "total": -10, "win_rate": 0.0, "expectancy": -10.0, "worst": -10})
    t.call("summarise", [[]], {"trades": 0, "total": 0, "win_rate": 0, "expectancy": 0, "worst": 0}, "Handle an empty journal first.")
