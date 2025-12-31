class Mitigation:
    """
    Abstract class for expressing mitigations
    """
    def __init__(self):
        self.result = True
        self.responses = []
        self.password = None

    def run(self, username=None):
        self.reset()

    def reset(self):
        self.result = True
        self.responses = []
        self.password = None