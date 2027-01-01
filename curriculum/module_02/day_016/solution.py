def is_breakout(closes, lookback):
    if len(closes) < lookback + 1:
        return False
    window = closes[-lookback - 1:-1]
    return closes[-1] > max(window)


print(is_breakout([10, 12, 11, 13], 3))
print(is_breakout([15, 12, 11, 13], 3))
