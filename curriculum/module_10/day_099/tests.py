def check(t):
    metrics = {"total_return": 0.1234, "cagr": 0.1, "volatility": 0.2, "sharpe": 0.5, "max_drawdown": -0.0987}
    head = "# Research report\n\nDESC\n\n"
    line = "return 12.3%, Sharpe 0.50, max drawdown -9.9%"
    tail = "\nLimitations: past results do not predict future results."
    t.call("build_report", ["DESC", {"A": metrics}, []], f"{head}A: {line}\n\nData warnings: none{tail}", "Compare each line, including empty lines and decimals.")
    t.call("build_report", ["DESC", {"A": metrics, "B": metrics}, ["x", "y"]], f"{head}A: {line}\nB: {line}\n\nData warnings: x; y{tail}", "Add one line per result and join the warnings with '; '.")
