from server.mitigations.mitigation import Mitigation


class Lockout(Mitigation):
    def run(self):
        super().reset()
        