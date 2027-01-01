def check(t):
    t.call("next_step", [200, 0], "ok")
    t.call("next_step", [429, 0], 1, "Wait 2 ** attempt seconds.")
    t.call("next_step", [503, 2], 4)
    t.call("next_step", [500, 1], 2, "500 itself is a server error too.")
    t.call("next_step", [404, 0], "give up", "Do not retry a wrong request.")
    t.call("next_step", [429, 3], "give up", "No attempts remain after the fourth.")
    t.call("next_step", [429, 1], "give up", "Use the max_attempts parameter.", max_attempts=2)
