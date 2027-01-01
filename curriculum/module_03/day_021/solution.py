def count_rows(path):
    with open(path) as file:
        file.readline()
        count = 0
        for line in file:
            count += 1
    return count


print(count_rows("data/aapl.csv"))
