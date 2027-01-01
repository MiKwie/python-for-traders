def check(t):
    from datetime import datetime, timezone
    moment = datetime(2025, 10, 1, tzinfo=timezone.utc)
    t.call("to_utc", [1759276800], moment, "This value is already in seconds. Pass timezone.utc.")
    t.call("to_utc", [1759276800000], moment, "Divide milliseconds by 1000.")
