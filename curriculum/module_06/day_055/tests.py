def check(t):
    import pandas as pd
    function = t.get("volume_colors")
    for closes, want in [([10.0, 11.0, 11.0, 9.0], ["gray", "green", "gray", "red"]), ([5.0, 4.0, 6.0], ["gray", "red", "green"])]:
        got = function(pd.DataFrame({"close": closes}))
        t.true(got is not None and got is not ..., "Return the colours from the function.", "Colours returned")
        t.true(list(got) == want, f"For closes {closes} the colours should be {want}.", f"Correct for closes {closes}")
