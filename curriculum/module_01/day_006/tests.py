def check(t):
    t.var("reward_risk", 2.5, "Divide reward by risk.")
    t.var("valid_trade", True, "Both conditions must hold.")
    t.rerun({"target": 2420, "spread": 0.5}, {"valid_trade": True}, "Exactly 2 and exactly 0.5 should both count.")
    t.rerun({"spread": 0.6}, {"valid_trade": False})
    t.rerun({"target": 2410}, {"valid_trade": False})
