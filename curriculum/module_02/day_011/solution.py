# AAPL closes, 10-14 March 2025
closes = [227.48, 220.84, 216.98, 209.68, 213.49]

average = sum(closes) / len(closes)
close_range = max(closes) - min(closes)

print(round(average, 2), round(close_range, 2))
