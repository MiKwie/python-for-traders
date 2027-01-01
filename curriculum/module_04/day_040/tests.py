def check(t):
    import numpy as np
    import pandas as pd
    def want(c, p):
        r = c.pct_change().dropna()
        g = (c.iloc[-1] / c.iloc[0]) ** (p / len(r)) - 1
        v = r.std() * np.sqrt(p)
        return {"cagr": g, "vol": v, "max_dd": (c / c.cummax() - 1).min(), "ratio": g / v}
    for name, p in [("gold", 252), ("btcusd", 365)]:
        c = pd.read_csv(f"data/{name}.csv")["close"]
        t.call("risk_report", [c], want(c, p), "Check the annualisation and the `periods` parameter.", periods=p)
