class CountdownTimer:
    def __init__(self, total_seconds):
        self.total_seconds = total_seconds
        self.remaining = total_seconds
        self.running = False

    def start(self):
        if not self.is_done:
            self.running = True

    def pause(self):
        self.running = False

    def reset(self):
        self.running = False
        self.remaining = self.total_seconds

    def tick(self):
        if self.running and self.remaining > 0:
            self.remaining -= 1
            if self.remaining == 0:
                self.running = False

    @property
    def is_done(self):
        return self.remaining == 0

    @property
    def display(self):
        m, s = divmod(self.remaining, 60)
        return f"{m:02d}:{s:02d}"
