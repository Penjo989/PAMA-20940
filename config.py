from pathlib import Path

### mitigations
CAPTCHA = "CAPTCHA"
TOTP = "TOTP"
PEPPER = "pepper"
LOCKOUT = "lockout"
RATE_LIMITTING = "rate limiting"


### hashing
PLAIN = "plain"
SHA256 = "sha256_salt"
ARGON2ID = "argon2id"
BYCRYPT = "bycrypt"

### server consts
SERVER_URL = "http://127.0.0.1:5000"
LOGIN_ENDPOINT = f"{SERVER_URL}/login"
SAVE_RESULTS_ENDPOINT = f"{SERVER_URL}/save_results"
DATABASE = 'users.db'
PEPPER_SECRET_CODE = "ProjectDoneByEyalAndDaniel"
MAX_LOGIN_ATTEMPTS = 10 #Max attempts before CAPTCHA is needed
GROUP_SEED = "411644648"
TOTP_SECRET_CODE = "EyalAndDanielTop"

### paths
ATTEMPTS_LOG = 'attempts.log'
SUMMARY_PATH = 'summary.log'
RESULTS_PATH = Path('results')

### attacker consts
BRUTE_FORCE = "BRUTE_FORCE"
PASSWORD_SPRAY = "PASSWORD_SPRAY"

### user categories
WEAK = "weak"
MEDIUM = "medium"
STRONG = "strong"

USER_CATEGORIES = [WEAK, MEDIUM, STRONG]

### run config
MITIGATIONS = [TOTP]
HASH_TYPE = BYCRYPT
ATTACK_TYPE = BRUTE_FORCE
