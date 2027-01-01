# AAPL highs, 3-10 March 2025
highs = [244.03, 240.07, 236.55, 237.86, 241.37, 236.16]

print(f"Last 3 highs: {highs[-3:]}")

today = highs[-1]
previous = highs[:-1]
print(f"Previous highs: {previous}")
print(f"New high today: {today > max(previous)}")
