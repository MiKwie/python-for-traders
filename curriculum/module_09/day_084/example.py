import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)-8s %(message)s", force=True)
log = logging.getLogger("bot")


def check_order(size, limit):
    log.debug("checking size %s", size)
    if size > limit:
        log.warning("size %s above limit %s, reduced", size, limit)
        return limit
    log.info("size %s accepted", size)
    return size


check_order(50, 100)
check_order(250, 100)
log.error("connection lost")
print("The debug line is hidden because the level is INFO")
