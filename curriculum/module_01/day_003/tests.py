def check(t):
    t.var("symbol", "BTCUSD", "Strip the spaces, change to upper case, and replace the slash with nothing.")
    t.var("message", "SELL BTCUSD at 64,250.50", "Check the spacing and the `:,.2f` format.")
    t.rerun({"raw_symbol": "eth/usd", "side": "BUY", "price": 3100}, {"message": "BUY ETHUSD at 3,100.00"})
