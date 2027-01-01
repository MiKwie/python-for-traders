def reward_risk(entry, stop, target):
    return abs(target - entry) / abs(entry - stop)


def review_trade(entry, stop, target):
    if entry == stop:
        return "REJECT: no stop distance"
    if reward_risk(entry, stop, target) < 2:
        return "REJECT: reward too small"
    return "ACCEPT"


print(review_trade(100, 100, 110))
print(review_trade(100, 95, 105))
print(review_trade(100, 95, 112))

for target in range(104, 113, 4):
    print(target, review_trade(100, 97, target))
