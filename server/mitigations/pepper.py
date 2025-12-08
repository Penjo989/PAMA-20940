from server.mitigations.mitigation import Mitigation


class Pepper(Mitigation):
    def run(self):
        super().reset()