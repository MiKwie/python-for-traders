def check(t):
    run = t.get("run_tests")
    def correct(prices):
        peak, worst = prices[0], 0.0
        for p in prices:
            peak = max(peak, p)
            worst = min(worst, p / peak - 1)
        return worst
    def from_start(prices):
        return min(0.0, min(prices) / prices[0] - 1)
    def always_negative(prices):
        return correct(prices) or -0.01
    try:
        run(correct)
    except AssertionError:
        t.true(False, "Your tests reject a correct drawdown function. Check the expected values.")
    t.true(True, "", "Correct code passes your tests")
    for faulty, name in [(from_start, "a version that only measures from the first price"), (always_negative, "a version that reports a drawdown when prices only rise")]:
        try:
            run(faulty)
        except Exception:
            t.true(True, "", f"Your tests catch {name}")
            continue
        t.true(False, f"Your tests do not catch {name}. Add an assert for it.")
