from server.mitigations.mitigation import Mitigation


class RateLimiting(Mitigation):
    def run(self, username=None):
        super().reset()