def check(t):
    t.call("average_entry", [[(100, 10.0), (300, 12.0)]], 11.5, "Weight each price by its quantity.")
    function = t.get("average_entry")
    t.true(function([]) is None, "Return None for an empty list.", "Empty input returns None")
    import typing
    hints = typing.get_type_hints(function)
    t.true(hints.get("fills") == list[tuple[int, float]], "Add the hint `fills: list[tuple[int, float]]`.", "Parameter hint is correct")
    t.true(hints.get("return") == (float | None), "Add the return hint `-> float | None`.", "Return hint is correct")
