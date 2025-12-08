from loguru import logger
from config import *

class HashingManager:
    def __init__(self, hash_type):
        self.hash_dict = {PLAIN: self.plain_text, SHA256: self.sha256_salt, ARGON2ID: self.argon2id,
                          BYCRYPT: self.bycrypt}
        self.hash_type = hash_type

        if self.hash_type not in self.hash_dict:
            logger.critical(f"Hash type {self.hash_type} is not supported.")
            raise NotImplementedError("Hash type not supported")

    def get_hash(self, input_str):
        return self.hash_dict[self.hash_type](input_str)

    def plain_text(self, input_str):
        return input_str

    def sha256_salt(self, input_str):
        raise NotImplementedError()

    def argon2id(self, input_str):
        raise NotImplementedError()

    def bycrypt(self, input_str):
        raise NotImplementedError()

