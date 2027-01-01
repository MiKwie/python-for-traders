class KillSwitch:
    def __init__(self, max_loss):
        self.max_loss = max_loss
        self.daily_pnl = 0.0
        self.triggered = False

    def record(self, pnl):
        self.daily_pnl += pnl
        if self.daily_pnl <= -self.max_loss:
            self.triggered = True

    def allowed(self):
        return not self.triggered

    def reset(self):
        self.daily_pnl = 0.0
        self.triggered = False


switch = KillSwitch(1_000)
switch.record(-1_200)
switch.record(500)
print(switch.allowed())
