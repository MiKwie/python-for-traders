rows = {"Strategy": {"cagr": 0.121, "sharpe": 0.74}, "Buy and hold": {"cagr": 0.298, "sharpe": 1.14}}

lines = ["# Example layout (made-up figures)", "", "| | CAGR | Sharpe |", "|---|---:|---:|"]
for name, metrics in rows.items():
    lines.append(f"| {name} | {metrics['cagr']:.1%} | {metrics['sharpe']:.2f} |")

print("\n".join(lines))
