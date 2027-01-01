def summarise(pnls):
    report = {"trades": 0, "total": 0, "win_rate": 0, "expectancy": 0, "worst": 0}
    if len(pnls) == 0:
        return report
    wins = 0
    for pnl in pnls:
        if pnl > 0:
            wins += 1
    report["trades"] = len(pnls)
    report["total"] = sum(pnls)
    report["win_rate"] = wins / len(pnls)
    report["expectancy"] = sum(pnls) / len(pnls)
    report["worst"] = min(pnls)
    return report


print(summarise([200, -100, 50, -50]))
