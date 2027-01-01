class Position:
    def __init__(self, symbol):
        self.symbol = symbol
        self.size = 0
        self.avg_price = 0.0

    def buy(self, quantity, price):
        # Update avg_price first, then size
        ...

    def pnl(self, price):
        return ...


position = Position("AAPL")
position.buy(100, 200)
position.buy(100, 210)
print(position.size, position.avg_price, position.pnl(208))
