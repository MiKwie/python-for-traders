from pathlib import Path

Path("sizing_tools.py").write_text('''
def shares_for_risk(budget, distance):
    return int(budget // distance)


if __name__ == "__main__":
    print("This line runs only when the file is started directly")
''')

from sizing_tools import shares_for_risk


def main():
    print(f"Shares: {shares_for_risk(1_000, 7.5)}")


if __name__ == "__main__":
    print(f"This script is running as {__name__}")
    main()
