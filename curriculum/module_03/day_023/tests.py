def check(t):
    import json
    for name in ("aapl", "eurusd"):
        path = f"data/metadata/{name}.json"
        with open(path) as file:
            info = json.load(file)
        t.call("describe", [path], f"{info['symbol']}: {info['rows']} rows", "Read both values from the file.")
