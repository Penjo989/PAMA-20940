from server.mitigations.mitigation import Mitigation


class RateLimiting(Mitigation):
    def run(self, username):
        super().reset()