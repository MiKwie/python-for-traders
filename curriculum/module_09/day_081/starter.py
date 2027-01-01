import json


def parse_quotes(text):
    return ...


sample = '{"symbol": "EURUSD", "quotes": [{"t": 1759276800, "bid": "1.1740", "ask": "1.1742"}]}'
print(parse_quotes(sample))
