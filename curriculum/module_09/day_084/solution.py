import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", force=True)


def process_fill(expected, actual, tolerance_bps=5):
    slippage = (actual / expected - 1) * 10_000
    if abs(slippage) > tolerance_bps:
        logging.warning("Slippage %.1f bp", slippage)
    else:
        logging.info("Slippage %.1f bp", slippage)
    return slippage


print(process_fill(100.0, 100.02))
print(process_fill(100.0, 100.20))
