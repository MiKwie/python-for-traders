class Position:
    def __init__(self, symbol):
        self.symbol = symbol
        self.size = 0
        self.avg_price = 0.0

    def buy(self, quantity, price):
        cost = self.size * self.avg_price + quantity * price
        self.size += quantity
        self.avg_price = cost / self.size

    def pnl(self, price):
        return (price - self.avg_price) * self.size


position = Position("AAPL")
position.buy(100, 200)
position.buy(100, 210)
print(position.size, position.avg_price, position.pnl(208))
