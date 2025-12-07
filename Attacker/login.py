import requests as requests
from loguru import logger
from config import *


class Login:
    @classmethod
    def attempt_login(cls, username, password, login_endpoint, mitigations):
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
            response = requests.post(login_endpoint, json=payload, timeout=10)
            return response.status_code == 200
        except requests.exceptions.ConnectionError as e:
            logger.critical(e)
            # if got connection error exit program
            exit(1)
        except requests.exceptions.RequestException as e:
            logger.error(e)
            return False

    @staticmethod
    def totp_login(user_name, password, login_endpoint):
        raise NotImplementedError()

    @staticmethod
    def captcha_login(user_name, password, login_endpoint):
        raise NotImplementedError()
