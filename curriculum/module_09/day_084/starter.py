import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", force=True)


def process_fill(expected, actual, tolerance_bps=5):
    return ...


print(process_fill(100.0, 100.02))
print(process_fill(100.0, 100.20))
