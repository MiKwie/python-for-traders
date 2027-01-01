price = 5_120.5
support = 5_050
resistance = 5_100

print(f"Above resistance: {price > resistance}")
print(f"Inside range: {support < price < resistance}")

entry = 5_105
stop = 5_085
target = 5_155
reward_risk = (target - entry) / (entry - stop)

print(f"Reward/risk: {reward_risk}")
print(f"Meets 2:1 minimum: {reward_risk >= 2}")
