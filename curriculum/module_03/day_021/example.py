with open("data/aapl.csv") as file:
    header = file.readline().strip()
    first = file.readline().strip()
    remaining = 0
    for line in file:
        remaining += 1

print(header)
print(first)
print(f"Data rows: {remaining + 1}")

with open("notes.txt", "w") as file:
    file.write("AAPL file checked\n")

with open("notes.txt") as file:
    print(file.read().strip())
