import json


def parse_quotes(text):
    mids = []
    for quote in json.loads(text)["quotes"]:
        mids.append((float(quote["bid"]) + float(quote["ask"])) / 2)
    return mids


sample = '{"symbol": "EURUSD", "quotes": [{"t": 1759276800, "bid": "1.1740", "ask": "1.1742"}]}'
print(parse_quotes(sample))
