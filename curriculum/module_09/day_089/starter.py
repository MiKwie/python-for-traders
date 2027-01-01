from pathlib import Path

Path("metrics.py").write_text('''
def win_rate(pnls):
    return ...
''')

from metrics import win_rate

result = win_rate([5, -2, 3, -1])
print(result)
