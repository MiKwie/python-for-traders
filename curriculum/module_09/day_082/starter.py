def next_step(status, attempt, max_attempts=4):
    return ...


for status, attempt in [(200, 0), (429, 0), (503, 2), (404, 0), (429, 3)]:
    print(status, attempt, next_step(status, attempt))
