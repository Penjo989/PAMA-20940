from config import *
from server.server_logger.attempt_log import AttemptLog

class ServerLogger:
    """
    Class in charge of logging all attempts and summarising them
    """
    def __init__(self, results_folder):
        self.results_folder = results_folder
        self.attempts = []
        self.group_seed = self.create_group_seed()

    def create_group_seed(self, id1=0, id2=0):
        # return id1 ^ id2 don't want to save our id's online :)
        return 411644648

    def log_attempt(self, time, success, category, hash_type, hash_latency, user_name, mitigations):
        """
        log login attempt by creating AttemptLog object
        :param time:
        :param success:
        :param category:
        :param hash_type:
        :param hash_latency:
        :param user_name:
        :param mitigations:
        """
        attempt = AttemptLog(time, success, category, hash_type, hash_latency, self.group_seed, user_name, mitigations)
        self.attempts.append(attempt)

        log_file_path = self.results_folder / ATTEMPTS_LOG
        with open(log_file_path, 'a') as f:
            f.write(str(attempt))

    def summarize_attempts(self):
        """
        writes summary of attempts
        """
        summary_log_path = self.results_folder / SUMMARY_PATH

        with open(summary_log_path, "w") as f:
            results = {"total_attemps": self.attempt_count, "attempts_per_second": self.attempts_per_second,
                       "time_to_first_success": self.time_to_first_success,
                       "success_rate_by_category": self.success_rate_by_category,
                       "average_latency_ms": self.average_hash_latency}
            f.write(','.join([result_name + ":" + str(result) for result_name, result in results.items()]))

    @property
    def attempt_count(self):
        return len(self.attempts)

    @property
    def attempts_per_second(self):
        first_attempt = None
        last_attempt = None

        for attempt in self.attempts:
            if first_attempt is None or first_attempt.time > attempt.time:
                first_attempt = attempt

            if last_attempt is None or last_attempt.time < attempt.time:
                last_attempt = attempt

        return (last_attempt.time - first_attempt.time).total_seconds()

    @property
    def time_to_first_success(self):
        first_attempt = None
        first_success = None

        for attempt in self.attempts:
            if first_attempt is None or first_attempt.time > attempt.time:
                first_attempt = attempt

            if attempt.success and (first_success is None or first_success.time > attempt.time):
                first_success = attempt

        if first_success is None:
            return None

        return (first_success.time - first_attempt.time).total_seconds()

    @property
    def success_rate_by_category(self):
        return ','.join([f'{category}:{self.category_success_rate(category)}' for category in USER_CATEGORIES])

    @property
    def average_hash_latency(self):
        hash_latency_sum = 0
        for attempt in self.attempts:
            hash_latency_sum += attempt.hash_latency

        return hash_latency_sum / self.attempt_count

    def category_success_rate(self, category):
        success_counter = 0

        category_users = []
        for attempt in self.attempts:
            if category in attempt.user_name:
                if attempt.success:
                    success_counter += 1
                if attempt.user_name not in category_users:
                    category_users.append(attempt.user_name)

        if len(category_users) == 0:
            return 0

        return success_counter / len(category_users)
