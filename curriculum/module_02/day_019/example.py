import math
from statistics import mean, stdev

# AAPL daily returns, 4-10 March 2025, from the closes
closes = [238.03, 235.93, 235.74, 235.33, 239.07, 227.48]
returns = []
for i in range(1, len(closes)):
    returns.append(closes[i] / closes[i - 1] - 1)

daily_vol = stdev(returns)
annual_vol = daily_vol * math.sqrt(252)

print(f"Mean daily return: {mean(returns):.3%}")
print(f"Daily volatility: {daily_vol:.3%}")
print(f"Annualised volatility: {annual_vol:.1%}")
