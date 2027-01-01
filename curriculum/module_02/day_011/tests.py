def check(t):
    closes = [227.48, 220.84, 216.98, 209.68, 213.49]
    t.var("average", sum(closes) / 5, "Divide the sum by the number of closes.")
    t.var("close_range", max(closes) - min(closes), "Subtract the lowest close from the highest.")
    t.rerun({"closes": [10.0, 20.0, 60.0]}, {"average": 30.0, "close_range": 50.0}, "Use `len(closes)` rather than a typed number.")
