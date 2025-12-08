from server.mitigations.mitigation import Mitigation


class Totp(Mitigation):
    def run(self):
        super().reset()