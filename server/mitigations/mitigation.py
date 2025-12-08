class Mitigation:
    def __init__(self):
        self.result = True
        self.responses = []
        self.password = None

    def run(self):
        self.reset()

    def reset(self):
        self.result = True
        self.responses = []
        self.password = None