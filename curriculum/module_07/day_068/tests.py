def check(t):
    t.call("parameter_pairs", [[10, 20, 50], [20, 50, 100]], [(10, 20), (10, 50), (10, 100), (20, 50), (20, 100), (50, 100)], "Include pairs where slow is exactly twice fast.")
    t.call("parameter_pairs", [[10, 30], [40, 90]], [(10, 40), (10, 90), (30, 90)], "Use the min_ratio parameter.", min_ratio=3)
    t.call("parameter_pairs", [[50], [20]], [])
