def check(t):
    t.call("simulate", [[10, 10, 12, 15], [10, 11, 14, 15], [1, 1, 0, 0], 105], [105, 115, 145, 155], "Trade at the open using yesterday's signal, then value at the close.")
    t.call("simulate", [[10, 20], [10, 20], [0, 0], 100], [100, 100], "Without a signal the cash does not change.")
    t.call("simulate", [[10, 10, 10], [10, 12, 8], [1, 1, 1], 100], [100, 120, 80], "Buy only once while the signal stays at 1.")
