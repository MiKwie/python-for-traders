def check(t):
    from statistics import stdev
    data = [0.01, -0.01, 0.02, 0.0]
    t.call("annualised_vol", [data], stdev(data) * 252 ** 0.5, "Multiply stdev by the square root of periods.")
    t.call("annualised_vol", [data], stdev(data) * 365 ** 0.5, "Use the `periods` parameter, not a fixed 252.", periods=365)
    t.call("annualised_vol", [[0.01]], 0.0)
