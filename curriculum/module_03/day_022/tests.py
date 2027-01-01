def check(t):
    import csv
    with open("data/aapl.csv", newline="") as file:
        expected = [float(r["close"]) for r in csv.DictReader(file)]
    t.call("load_closes", ["data/aapl.csv"], expected, "Return floats, in file order.")
    with open("check_closes.csv", "w") as file:
        file.write("close,date\n10.5,2025-01-02\n11,2025-01-03\n")
    t.call("load_closes", ["check_closes.csv"], [10.5, 11.0], "Look the column up by name, not by position.")
