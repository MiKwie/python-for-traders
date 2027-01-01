breakout = False
pullback = True
loss_limit_hit = False

take_trade = (breakout or pullback) and not loss_limit_hit

print(take_trade)
