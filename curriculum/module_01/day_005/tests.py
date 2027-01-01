def check(t):
    t.var("take_trade", True, "Either setup is enough, as long as the loss limit was not hit.")
    t.rerun({"loss_limit_hit": True}, {"take_trade": False})
    t.rerun({"breakout": True, "loss_limit_hit": True}, {"take_trade": False}, "Put brackets around the `or` part.")
    t.rerun({"pullback": False}, {"take_trade": False})
