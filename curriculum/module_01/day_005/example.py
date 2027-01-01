market_open = True
trend_up = True
news_blackout = False

can_buy = market_open and trend_up and not news_blackout

print(f"Can buy: {can_buy}")

news_blackout = True
can_buy = market_open and trend_up and not news_blackout
print(f"Can buy during blackout: {can_buy}")
