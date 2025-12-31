from server.mitigations.mitigation import Mitigation
from config import PEPPER_SECRET_CODE

class Pepper(Mitigation):
    def run(self, username=None):
        super().reset()
        # give pepper secret code form config file
        self.password = PEPPER_SECRET_CODE

