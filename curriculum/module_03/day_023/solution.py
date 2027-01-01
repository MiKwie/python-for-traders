import json


def describe(path):
    with open(path) as file:
        info = json.load(file)
    return f"{info['symbol']}: {info['rows']} rows"


print(describe("data/metadata/aapl.json"))
