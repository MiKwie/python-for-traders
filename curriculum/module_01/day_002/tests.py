def check(t):
    t.var("pip_value", 2.5, "Multiply units by the pip size.")
    t.var("pnl", 105.0, "Multiply the pip value by the pips gained.")
    t.rerun({"units": 13_333, "pips_gained": 7}, {"pnl": 9.33}, "Check that you round to 2 decimals and use the variables.")
