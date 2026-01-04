import time
from loguru import logger
from config import *
from hashlib import sha256
from argon2 import PasswordHasher
import bcrypt
import os


class HashingManager:
    """
    Class responsible for hashing passwords
    """
    def __init__(self, hash_type):
        self.hash_dict = {PLAIN: self.plain_text, SHA256: self.sha256_salt, ARGON2ID: self.argon2id,
                          BYCRYPT: self.bycrypt}
        self.hash_type = hash_type

        if self.hash_type not in self.hash_dict:
            logger.critical(f"Hash type {self.hash_type} is not supported.")
            raise NotImplementedError("Hash type not supported")

    def get_hash(self, input_str, pepper=None, salt_to_use=None):
        start_time = time.perf_counter()

        # If pepper has value, hash with it
        hash = self.hash_dict[self.hash_type](input_str, pepper, salt_to_use)
        hash_latency = time.perf_counter() - start_time
        return hash, hash_latency

    def plain_text(self, input_str, pepper=None, salt_to_use=None):
        if pepper:
            input_str += pepper
        return input_str

    def sha256_salt(self, input_str, pepper=None, salt_to_use=None):
        """
        hash inputs_str using sha256_salt
        :param input_str:
        :param pepper:
        :param salt_to_use:
        :return: hashed input
        """
        if pepper:
            input_str += pepper
        salt = salt_to_use if salt_to_use else os.urandom(16).hex()
        string_to_hash = input_str + salt
        hashed_string = sha256(string_to_hash.encode("utf-8")).hexdigest()
        return f"sha256${salt}${hashed_string}"

    def argon2id(self, input_str, pepper=None, salt_to_use=None):
        """
        hash inputs_str using argon2id
        :param input_str:
        :param pepper:
        :param salt_to_use:
        :return: hashed input
        """
        if pepper:
            input_str += pepper
        ph = PasswordHasher(1, 65536, 1)
        if salt_to_use:
            try:
                ph.verify(salt_to_use, input_str)
                return salt_to_use
            except Exception:
                return "Invalid password."

        return ph.hash(input_str)

    def bycrypt(self, input_str, pepper=None, salt_to_use=None):
        """
        hash inputs_str using bcrypt
        :param input_str:
        :param pepper:
        :param salt_to_use:
        :return: hashed input
        """
        if pepper:
            input_str += pepper
        bytes_input = input_str.encode("utf-8")
        if salt_to_use:
            try:
                if bcrypt.checkpw(bytes_input, salt_to_use.encode("utf-8")):
                    return salt_to_use
                return "invalid"
            except Exception:
                return "invalid"
        salt = bcrypt.gensalt(12)
        return bcrypt.hashpw(bytes_input, salt).decode("utf-8")
