def build_report(description, results, problems):
    """Create the text of the research report."""
    lines = ["# Research report", "", description, ""]
    for label, metrics in results.items():
        lines.append(
            f"{label}: return {metrics['total_return']:.1%}, "
            f"Sharpe {metrics['sharpe']:.2f}, "
            f"max drawdown {metrics['max_drawdown']:.1%}"
        )
    warnings = "none"
    if problems:
        warnings = "; ".join(problems)
    lines.append("")
    lines.append(f"Data warnings: {warnings}")
    lines.append("Limitations: past results do not predict future results.")
    return "\n".join(lines)


# --- Try it ---
from research_kit import load_prices, performance

returns = load_prices("data/aapl.csv")["close"].pct_change().dropna()
print(build_report("AAPL buy and hold", {"Full period": performance(returns)}, []))
