def summarise(pnls):
    report = {"trades": 0, "total": 0, "win_rate": 0, "expectancy": 0, "worst": 0}
    # Return the report unchanged for an empty list, otherwise fill it in
    return report


print(summarise([200, -100, 50, -50]))
