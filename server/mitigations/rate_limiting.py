import time
from flask import jsonify
from server.mitigations.mitigation import Mitigation


class RateLimiting(Mitigation):
    MAX_REQUESTS = 1000
    REQUEST_EXPIRATION_TIME = 60
    def __init__(self):
        super().__init__()
        self.login_attempts = []

    def run(self, username=None):
        super().reset()

        # add current attempt
        current_time = time.time()
        self.login_attempts.append(current_time)

        # remove old attempts (older then 60 seconds)
        for i, attempt in enumerate(self.login_attempts):
            if current_time - attempt < self.REQUEST_EXPIRATION_TIME:
                break

        self.login_attempts = self.login_attempts[i:]

        # if got too much requests - raise violation
        if len(self.login_attempts) >= self.MAX_REQUESTS:
            self.result = False
            self.responses.append((jsonify({'message': 'Rate-Limiting Violation'}), 402))
        else:
            self.result = True





