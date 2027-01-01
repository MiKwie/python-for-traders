class Account:
    def __init__(self, cash):
        self.cash = cash
        self.positions = {}

    def trade(self, symbol, quantity, price):
        self.cash -= quantity * price
        self.positions[symbol] = self.positions.get(symbol, 0) + quantity

    def value(self, prices):
        total = self.cash
        for symbol, quantity in self.positions.items():
            total += quantity * prices[symbol]
        return total


account = Account(50_000)
account.trade("AAPL", 100, 238.03)
account.trade("AAPL", -40, 239.07)

print(account.positions)
print(f"Cash: {account.cash:,.2f}")
print(f"Value: {account.value({'AAPL': 227.48}):,.2f}")
