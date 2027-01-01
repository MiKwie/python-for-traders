def check(t):
    with open("data/aapl.csv") as file:
        expected = len(file.readlines()) - 1
    t.call("count_rows", ["data/aapl.csv"], expected, "Do not count the header.")
    with open("check_rows.csv", "w") as file:
        file.write("date,close\n2025-01-02,1\n2025-01-03,2\n")
    t.call("count_rows", ["check_rows.csv"], 2, "Use the path parameter.")
