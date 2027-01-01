from pathlib import Path

Path("metrics.py").write_text('''
def win_rate(pnls):
    if not pnls:
        return 0.0
    wins = 0
    for pnl in pnls:
        if pnl > 0:
            wins += 1
    return wins / len(pnls)
''')

from metrics import win_rate

result = win_rate([5, -2, 3, -1])
print(result)
