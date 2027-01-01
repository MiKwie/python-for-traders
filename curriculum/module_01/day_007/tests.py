def check(t):
    t.var("regime", "NORMAL", "22 is at least 15 but below 30.")
    t.var("size_multiplier", 1.0)
    t.rerun({"vix": 30}, {"regime": "HIGH", "size_multiplier": 0.5})
    t.rerun({"vix": 15}, {"regime": "NORMAL", "size_multiplier": 1.0}, "Exactly 15 counts as NORMAL.")
    t.rerun({"vix": 11.5}, {"regime": "LOW", "size_multiplier": 1.25})
