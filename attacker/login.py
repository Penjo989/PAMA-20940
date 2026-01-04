import requests as requests
from loguru import logger
from config import *
import pyotp

session = requests.Session()

class Login:
    @classmethod
    def attempt_login(cls, username, password, login_endpoint, mitigations):
        # pick correct login type
        if TOTP in mitigations:
            login_result = cls.totp_login(username, password, login_endpoint)
        elif CAPTCHA in mitigations:
            login_result = cls.captcha_login(username, password, login_endpoint)
        else:
            login_result = cls.login(username, password, login_endpoint)
        if login_result:
            logger.info(f"Successfully connected to {username} with password {password}!")
        return login_result

    @staticmethod
    def login(username, password, login_endpoint):
        payload = {"username": username, "password": password}
        try:
            response = session.post(login_endpoint, json=payload, timeout=10)
            return response.status_code == 200
        except requests.exceptions.ConnectionError as e:
            logger.critical(e)
            # if got connection error exit program
            exit(1)
        except requests.exceptions.RequestException as e:
            logger.error(e)
            return False

    @staticmethod
    def totp_login(username, password, login_endpoint):
        payload = {"username": username, "password": password}
        admin_endpoint = login_endpoint.replace("/login", "/login_totp")

        totp = pyotp.TOTP(TOTP_SECRET_CODE)
        payload['totp_code'] = totp.now()

        try:
            response = session.post(admin_endpoint, json=payload, timeout=10)
        except requests.exceptions.RequestException as e:
            logger.error(e)
            return False
        return response.status_code == 200


    @staticmethod
    def captcha_login(username, password, login_endpoint):
        payload = {"username": username, "password": password, "group_seed": GROUP_SEED}
        captcha_endpoint = login_endpoint.replace("/login", "/login_captcha")
        admin_endpoint = login_endpoint.replace("/login", "/admin/get_captcha_token")

        try:
            response = session.post(captcha_endpoint, json=payload, timeout=10)

            if 'CAPTCHA_REQUIRED' in response.text:
                logger.info(f"Requesting CAPTCHA token for user {username}.")
                token_response = requests.post(admin_endpoint, json=payload, timeout=10)

                if token_response.status_code == 200:
                    payload['captcha_token'] = token_response.json().get('captcha_token')
                    logger.info(f"Received CAPTCHA token for {username}.")
                    final_response = session.post(captcha_endpoint, json=payload, timeout=10)
                    return final_response.status_code == 200
                else:
                    logger.error(f"Failed to get CAPTCHA token for {username}. Status: {token_response.status_code}")
                    return False

            if response.status_code == 200:
                return True

            return False

        except requests.exceptions.RequestException as e:
            logger.error(e)
            return False