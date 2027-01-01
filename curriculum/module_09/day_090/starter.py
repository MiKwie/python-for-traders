class KillSwitch:
    def __init__(self, max_loss):
        self.max_loss = max_loss
        # Add daily_pnl and a flag that remembers the trigger

    def record(self, pnl):
        ...

    def allowed(self):
        return ...

    def reset(self):
        ...


switch = KillSwitch(1_000)
switch.record(-1_200)
switch.record(500)
print(switch.allowed())
