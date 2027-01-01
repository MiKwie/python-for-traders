# AAPL closes, 3-7 March 2025
closes = [238.03, 235.93, 235.74, 235.33, 239.07]

print(f"Days: {len(closes)}")
print(f"Highest close: {max(closes)}")
print(f"Average close: {sum(closes) / len(closes):.2f}")

closes.append(227.48)   # 10 March 2025
print(f"Days after update: {len(closes)}")
print(f"Lowest close: {min(closes)}")
