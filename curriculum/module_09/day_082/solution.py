def next_step(status, attempt, max_attempts=4):
    if status == 200:
        return "ok"
    can_retry = status == 429 or status >= 500
    if can_retry and attempt + 1 < max_attempts:
        return 2 ** attempt
    return "give up"


for status, attempt in [(200, 0), (429, 0), (503, 2), (404, 0), (429, 3)]:
    print(status, attempt, next_step(status, attempt))
