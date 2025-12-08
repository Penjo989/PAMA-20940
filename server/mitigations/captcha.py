from server.mitigations.mitigation import Mitigation


class Captcha(Mitigation):
    def run(self):
        super().reset()