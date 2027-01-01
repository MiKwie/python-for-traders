def check(t):
    kind = t.get("RiskConfig")
    c = kind()
    for name, value in [("max_risk", 0.01), ("max_positions", 5), ("stop_atr", 2.0)]:
        t.true(getattr(c, name, None) == value, f"`{name}` should exist with the default {value}.", f"`{name}` default is correct")
    t.raises("RiskConfig", [0.10], ValueError, "Reject a max_risk above 0.05.")
    t.raises("RiskConfig", [0], ValueError, "Reject a max_risk of 0.")
    t.raises("RiskConfig", [0.01, 0], ValueError, "Reject max_positions below 1.")
    t.true(kind(0.05, 1).max_risk == 0.05, "Exactly 0.05 should be allowed.", "The limits themselves are valid")
    try:
        c.max_risk = 0.5
    except Exception:
        t.true(True, "", "The config cannot be changed later")
    else:
        t.true(False, "Keep `frozen=True` so settings cannot change later.")
