import psutil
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
        # Capture current resource usage
        cpu_usage = psutil.cpu_percent()
        memory_usage = psutil.virtual_memory().percent  # RAM usage percentage

        # Pass the new metrics to the AttemptLog
        attempt = AttemptLog(time, success, category, hash_type, hash_latency,
                             self.group_seed, user_name, mitigations,
                             cpu_usage, memory_usage)
        self.attempts.append(attempt)

        log_file_path = self.results_folder / ATTEMPTS_LOG
        with open(log_file_path, 'a') as f:
            f.write(str(attempt))

    def summarize_attempts(self):
        """
        writes summary of attempts with 3 decimal places for numerical values
        """
        summary_log_path = self.results_folder / SUMMARY_PATH

        # Prepare results with float formatting
        results = {
            "total_attempts": self.attempt_count,
            "attempts_per_second": f"{self.attempts_per_second:.3f}",
            "time_to_first_success": f"{self.time_to_first_success:.3f}" if self.time_to_first_success else "None",
            "success_rate_by_category_percent": self.success_rate_by_category,
            "average_latency_ms": f"{self.average_hash_latency:.3f}",
            "average_cpu_usage_percent": f"{self.average_cpu_usage:.3f}",
            "average_ram_usage_percent": f"{self.average_ram_usage:.3f}"
        }

        with open(summary_log_path, "w") as f:
            f.write('\n'.join([f"{name}: {val}" for name, val in results.items()]))
    @property
    def average_cpu_usage(self):
        if not self.attempts: return 0
        return sum(a.cpu_usage for a in self.attempts) / self.attempt_count

    @property
    def average_ram_usage(self):
        if not self.attempts: return 0
        return sum(a.memory_usage for a in self.attempts) / self.attempt_count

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

        total_time = (last_attempt.time - first_attempt.time).total_seconds()

        if total_time == 0: return 0
        return self.attempt_count / total_time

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

        if self.attempt_count == 0:
            return 0

        hash_latency_sum = 0
        for attempt in self.attempts:
            hash_latency_sum += attempt.hash_latency

        # Calculate average in seconds
        avg_latency_sec = hash_latency_sum / self.attempt_count

        # Convert to milliseconds
        avg_latency_ms = avg_latency_sec * 1000

        return avg_latency_ms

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

        return (success_counter / len(category_users)) * 100
