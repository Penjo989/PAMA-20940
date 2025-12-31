from datetime import datetime

import requests
from loguru import logger

from config import MITIGATIONS, PLAIN, SHA256, ARGON2ID, BYCRYPT, RESULTS_PATH, ATTACK_TYPE, HASH_TYPE, PEPPER_SECRET_CODE, PEPPER, MAX_LOGIN_ATTEMPTS, CAPTCHA
from server.db_manager import DBManager
from hashing_manager import HashingManager
from flask import jsonify

from server.mitigations.mitigation_runner import MitigationRunner
from server.server_logger.server_logger import ServerLogger


class ServerBackend:
    """
    Class responsible for all backend operations of flask server
    """
    def __init__(self, mitigations=MITIGATIONS, hash_type=HASH_TYPE):
        self.results_folder = self.create_results_folder(mitigations, hash_type)
        self.mitigation_names = mitigations
        self.mitigation_runner = MitigationRunner(self.mitigation_names)
        self.db_manager = DBManager
        self.server_logger = ServerLogger(self.results_folder)
        self.hashing_manager = HashingManager(hash_type)
        #If pepper is in mitigations give it secret password
        self.pepper_secret_code = PEPPER_SECRET_CODE if PEPPER in mitigations else None

    def create_results_folder(self, mitigations, hash_type):
        path = RESULTS_PATH / f"{ATTACK_TYPE}_{hash_type}_{'_'.join(mitigations)}"
        path.mkdir(parents=True, exist_ok=True)

        return path

    def register_user(self, username, password):
        # check if password and name are not None
        if not username or not password:
            return jsonify({'message': 'Missing data'}), 400

        # check if user already exists
        if self.db_manager.get_user(username):
            return jsonify({'message': 'User already exists'}), 409

        # get hashed password with pepper
        hashed_password, _ = self.hashing_manager.get_hash(password, self.pepper_secret_code, None)

        # try adding user
        if self.db_manager.add_user(username, hashed_password):
            return jsonify({'message': 'Registration successful'}), 201

        return jsonify({'message': 'Registration failed'}), 500

    def login_attempt(self, username, password):
        # get correct password from db
        correct_password = self.db_manager.get_password(username)
        if not correct_password:
            return jsonify({'message': 'Invalid credentials'}), 401

        # get salt
        extracted_salt = None
        if self.hashing_manager.hash_type == SHA256:
            extracted_salt = correct_password.split("$")[1]
        elif self.hashing_manager.hash_type in [BYCRYPT, ARGON2ID]:
            extracted_salt = correct_password

        # run mitigations
        self.mitigation_runner.run(username)

        # if mitigations caught violation
        if self.mitigation_runner.result == False:
            return jsonify(self.mitigation_runner.responses[0]), 401

        # get hash of input password
        hashed_password, hash_latency = self.hashing_manager.get_hash(password, self.mitigation_runner.password, extracted_salt)
        result = (correct_password == hashed_password)
        time = datetime.now()

        self.server_logger.log_attempt(time, result, "temp", self.hashing_manager.hash_type, hash_latency, username,
                                       MITIGATIONS)
        # return result
        if result:
            return jsonify({'message': 'Login successful'}), 200
        else:
            return jsonify({'message': 'Invalid credentials'}), 401

    def save_results(self):
        self.server_logger.summarize_attempts()
        logger.info("Saving Results Server...")

        return jsonify({
            'message': 'Results Saved',
        }), 200