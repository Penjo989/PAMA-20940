from config import *
from server.server_logger.attempt_log import AttemptLog


class ServerLogger:
    def __init__(self, results_folder):
        self.results_folder = results_folder
        self.attempts = []
        self.group_seed = self.create_group_seed()

    def create_group_seed(self, id1=0, id2=0):
        # return id1 ^ id2 don't want to save our id's online :)
        return 411644648

    def log_attempt(self, time, success, category, hash_type, hash_latency, user_name, mitigations):
        attempt = AttemptLog(time, success, category, hash_type, hash_latency, self.group_seed, user_name, mitigations)
        self.attempts.append(attempt)

        log_file_path = self.results_folder / ATTEMPTS_LOG
        with open(log_file_path, 'a') as f:
            f.write(str(attempt))