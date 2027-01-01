def check(t):
    import logging
    records = []
    class Collect(logging.Handler):
        def emit(self, record):
            records.append(record.levelname)
    handler = Collect()
    root = logging.getLogger()
    root.setLevel(logging.INFO)
    root.addHandler(handler)
    try:
        t.call("process_fill", [100.0, 100.02], 2.0, "Slippage is (actual / expected - 1) * 10,000.", tol=1e-6)
        t.true(records == ["INFO"], "A small slippage should log exactly one info message.", "Info for normal fills")
        records.clear()
        t.call("process_fill", [100.0, 99.80], -20.0)
        t.true(records == ["WARNING"], "A large slippage in either direction should log one warning. Use `abs()`.", "Warning for unusual fills")
        records.clear()
        t.call("process_fill", [100.0, 100.20], 20.0, tolerance_bps=50)
        t.true(records == ["INFO"], "Use the tolerance_bps parameter.", "Tolerance parameter is used")
    finally:
        root.removeHandler(handler)
