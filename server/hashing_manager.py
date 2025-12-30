import time

from loguru import logger
from config import *
from hashlib import sha256
from argon2 import PasswordHasher
import bcrypt
import os

class HashingManager:
    def __init__(self, hash_type):
        self.hash_dict = {PLAIN: self.plain_text, SHA256: self.sha256_salt, ARGON2ID: self.argon2id,
                          BYCRYPT: self.bycrypt}
        self.hash_type = hash_type

        if self.hash_type not in self.hash_dict:
            logger.critical(f"Hash type {self.hash_type} is not supported.")
            raise NotImplementedError("Hash type not supported")

#If pepper has value, hash with it
    def get_hash(self, input_str, pepper = None):
        start_time = time.time()
        hash = self.hash_dict[self.hash_type](input_str, pepper)

        hash_latency = time.time() - start_time
        return hash, hash_latency

    def plain_text(self, input_str, pepper = None):
        if pepper:
            input_str += pepper
        return input_str

    def sha256_salt(self, input_str, pepper = None):
        if pepper:
            input_str += pepper
        salt = os.urandom(16).hex()
        string_to_hash = input_str + salt
        hashed_string = sha256(string_to_hash.encode("utf-8")).hexdigest()
        return f"sha256${salt}${hashed_string}"

    def argon2id(self, input_str, pepper = None):
        if pepper:
            input_str += pepper
        ph = PasswordHasher(1, 65536, 1)
        return ph.hash(input_str)

    def bycrypt(self, input_str, pepper = None):
        if pepper:
            input_str += pepper
        bytes = input_str.encode("utf-8")
        salt = bcrypt.gensalt(12)
        return bcrypt.hashpw(bytes, salt).decode("utf-8")
