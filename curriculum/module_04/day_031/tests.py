def check(t):
    import numpy as np
    t.call("capped_returns", [[100, 120, 90, 91], 0.10], np.array([0.10, -0.10, 91 / 90 - 1]), "Cap both the top and the bottom.")
    t.call("capped_returns", [[100, 101, 100], 0.5], np.array([0.01, 100 / 101 - 1]), "Small returns should stay unchanged.")
