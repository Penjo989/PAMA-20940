from flask import jsonify

from server.mitigations.mitigation import Mitigation
from server.db_manager import DBManager
from config import MAX_LOGIN_ATTEMPTS
import uuid

#Username, value
CAPTCHA_TOKENS = {}


class Captcha(Mitigation):

    def run(self, username=None):
        super().reset()

        # check if user is in tokens
        if username in CAPTCHA_TOKENS:
            self.result = False
            self.responses.append(({'message': 'CAPTCHA_REQUIRED', 'reason': 'token_expected'}), 403)
            return

        # get failed attempts
        failed_attempts = DBManager.get_failed_attempts(username)

        # check if passed max attempts
        if failed_attempts >= MAX_LOGIN_ATTEMPTS:
            self.result = False
            self.responses.append({'message': 'CAPTCHA_REQUIRED', 'reason': f'exceeded_{MAX_LOGIN_ATTEMPTS}_attempts'})

    def generate_token(self, username):
        token = str(uuid.uuid4())
        CAPTCHA_TOKENS[username] = token
        return token


    def validate_token(self, username, token):
        if username not in CAPTCHA_TOKENS:
            return False

        if CAPTCHA_TOKENS[username] == token:
            del CAPTCHA_TOKENS[username]
            return True
        return False
