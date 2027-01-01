def check(t):
    import json
    text = json.dumps({"symbol": "X", "quotes": [{"t": 1, "bid": "1.0", "ask": "1.2"}, {"t": 2, "bid": "2", "ask": "4"}]})
    t.call("parse_quotes", [text], [1.1, 3.0], "Convert bid and ask to float, then average them.")
    t.call("parse_quotes", ['{"symbol": "X", "quotes": []}'], [], "No quotes should give an empty list.")
