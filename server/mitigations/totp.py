from flask import jsonify

from server.mitigations.mitigation import Mitigation
import pyotp
from config import TOTP_SECRET_CODE

class Totp(Mitigation):
    def run(self, username=None):
        super().reset()

        #self.result = False
        self.responses.append(jsonify({'message': 'TOTP_REQUIRED', 'reason': 'token_expected'}))


    def verify_code(self, code):
        totp = pyotp.TOTP(TOTP_SECRET_CODE)
        return totp.verify(code)
