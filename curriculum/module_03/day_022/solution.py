import csv


def load_closes(path):
    closes = []
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            closes.append(float(row["close"]))
    return closes


closes = load_closes("data/aapl.csv")
print(len(closes), closes[:3])
