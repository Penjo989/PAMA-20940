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