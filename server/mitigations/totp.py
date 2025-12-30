from server.mitigations.mitigation import Mitigation


class Totp(Mitigation):
    def run(self, username=None):
        super().reset()