from dataclasses import dataclass
from datetime import datetime

@dataclass
class AttemptLog(object):
    time: datetime
    success: bool
    category: str
    hash_type: str
    hash_latency: float
    group_seed: int
    user_name: str
    mitigations: list
    cpu_usage: float     # New field for CPU percentage
    memory_usage: float  # New field for RAM percentage

    def __str__(self):
        return (f""
                f"time={self.time},"
                f"group_seed={self.group_seed},"
                f"user_name={self.user_name},"
                f"hash_type={self.hash_type},"
                f"mitigations={self.mitigations},"
                f"result={self.success},"
                f"latency={self.hash_latency},"
                f"cpu_usage={self.cpu_usage}%,"    
                f"memory_usage={self.memory_usage}%\n")