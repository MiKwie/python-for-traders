def simulate(opens, closes, signals, cash):
    shares = 0
    wanted = 0
    values = []
    for open_, close, signal in zip(opens, closes, signals):
        if wanted == 1 and shares == 0:
            shares = cash // open_
            cash -= shares * open_
        elif wanted == 0 and shares > 0:
            cash += shares * open_
            shares = 0
        values.append(cash + shares * close)
        wanted = signal
    return values


print(simulate([10, 10, 12, 15], [10, 11, 14, 15], [1, 1, 0, 0], 105))
