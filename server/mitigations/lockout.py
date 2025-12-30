import time
from flask import jsonify
from server.mitigations.mitigation import Mitigation


class Lockout(Mitigation):
    MAX_REQUESTS = 5
    REQUEST_EXPIRATION_TIME = 60
    def __init__(self):
        super().__init__()
        self.user_login_attempts = {}

    def run(self, username):
        super().reset()

        # add current attempt
        current_time = time.time()
        if username in self.user_login_attempts:
            self.user_login_attempts[username].append(current_time)
        else:
            self.user_login_attempts[username] = [current_time]


        # remove old attempts (older then 60 seconds)
        for i, attempt in enumerate(self.user_login_attempts[username]):
            if current_time - attempt < self.REQUEST_EXPIRATION_TIME:
                break

        self.user_login_attempts[username] = self.user_login_attempts[username][i:]

        # if got too much requests - raise violation
        if len(self.user_login_attempts[username]) >= self.MAX_REQUESTS:
            self.result = False
            self.responses.append((jsonify({'message': 'Lock-Out Violation'}), 403))
        else:
            self.result = True

