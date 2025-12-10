from pathlib import Path

### mitigations
CAPTCHA = "CAPTCHA"
TOTP = "TOTP"
PEPPER = "pepper"
LOCKOUT = "lockout"
RATE_LIMITTING = "rate limiting"

# define which mitigations are run on the server here
MITIGATIONS = []

### hashing
PLAIN = "plain"
SHA256 = "sha256_salt"
ARGON2ID = "argon2id"
BYCRYPT = "bycrypt"


### server consts
SERVER_URL = "http://127.0.0.1:5000"
LOGIN_ENDPOINT = f"{SERVER_URL}/login"
DATABASE = 'users.db'


### paths
ATTEMPTS_LOG = 'attempts.log'
SUMMARY_PATH = 'summary.log'
RESULTS_PATH = Path('results')

### attacker consts
BRUTE_FORCE = "BRUTE_FORCE"
PASSWORD_SPRAY = "PASSWORD_SPRAY"
ATTACK_TYPE = BRUTE_FORCE # select attack type




