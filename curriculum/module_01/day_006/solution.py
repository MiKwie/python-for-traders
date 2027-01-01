entry = 2400
stop = 2390
target = 2425
spread = 0.3

reward_risk = (target - entry) / (entry - stop)
valid_trade = reward_risk >= 2 and spread <= 0.5

print(reward_risk, valid_trade)
