def check(t):
    from research_kit import StrategyConfig, add_indicators, build_report, generate_signals, load_prices
    from research_kit import performance, run_backtest, validate_prices
    function = t.get("run_research")
    for path, config, split in [("data/aapl.csv", StrategyConfig("Trend"), "2025-01-01"), ("data/gold.csv", StrategyConfig("Fast", 10, 30, 8.0), "2024-07-01")]:
        out = function(path, config, split)
        t.true(isinstance(out, tuple) and len(out) == 2, "Return two values: the report and the figure.", "Returns report and figure")
        report, fig = out
        df = load_prices(path)
        r = run_backtest(generate_signals(add_indicators(df, config.fast, config.slow), config), config)
        r = r[r["ready"]]
        a, b = r[r.index < split], r[r.index >= split]
        want = build_report(config.describe(), {
            "In-sample strategy": performance(a["net"]), "In-sample hold": performance(a["returns"]),
            "Out-of-sample strategy": performance(b["net"]), "Out-of-sample hold": performance(b["returns"])}, validate_prices(df))
        got, exp = str(report).split("\n"), want.split("\n")
        for i in range(max(len(got), len(exp))):
            mine = got[i] if i < len(got) else "(missing)"
            right = exp[i] if i < len(exp) else "(no line)"
            label = right.split(":")[0]
            t.true(mine == right, f"Report line {i + 1} ({label}) is not right yet. Yours is: {mine!r}. Check the split, the `ready` rows and the columns used.", f"Report line {i + 1} is correct")
        t.true(getattr(fig, "data", None) is not None and len(fig.data) == 3, "Return the figure from plot_backtest as the second value.", "Figure is complete")
        t.true(fig.layout.title.text == config.describe(), "Use config.describe() as the chart title.", "Chart title is correct")
    with open("check_short.csv", "w") as file:
        file.write("date,close\n2025-01-02,1\n2025-01-03,2\n")
    t.raises("run_research", ["check_short.csv", StrategyConfig("T"), "2025-01-03"], ValueError, "Stop when validation reports an ERROR.")
