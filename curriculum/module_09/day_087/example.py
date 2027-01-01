def position_size(capital, risk, entry, stop):
    distance = abs(entry - stop)
    if distance == 0:
        raise ValueError("stop equals entry")
    return int(capital * risk // distance)


def test_normal_case():
    assert position_size(100_000, 0.01, 50, 48) == 500


def test_short_uses_same_size():
    assert position_size(100_000, 0.01, 50, 52) == 500


def test_zero_distance_is_rejected():
    try:
        position_size(100_000, 0.01, 50, 50)
    except ValueError:
        return
    assert False, "expected a ValueError"


for test in [test_normal_case, test_short_uses_same_size, test_zero_distance_is_rejected]:
    test()
    print(f"PASSED {test.__name__}")
