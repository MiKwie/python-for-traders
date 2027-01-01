def build_report(description, results, problems):
    """Create the text of the research report."""
    lines = ["# Research report", "", description, ""]
    # Add the results, the warnings and the limitations
    return "\n".join(lines)


# --- Try it ---
from research_kit import load_prices, performance

returns = load_prices("data/aapl.csv")["close"].pct_change().dropna()
print(build_report("AAPL buy and hold", {"Full period": performance(returns)}, []))
