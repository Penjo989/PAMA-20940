from config import MITIGATIONS, PLAIN, SHA256, ARGON2ID, BYCRYPT
from server.db_manager import DBManager
from hashing_manager import HashingManager
from flask import jsonify

from server.mitigations.mitigation_runner import MitigationRunner

class ServerBackend:
    def __init__(self, mitigations=MITIGATIONS, hash_type=PLAIN):
        self.mitigation_runner = MitigationRunner(mitigations)
        self.db_manager = DBManager
        self.server_logger = None
        self.hashing_manager = HashingManager(hash_type)

    def register_user(self, username, password):
        # check if password and name are not None
        if not username or not password:
            return jsonify({'message': 'Missing data'}), 400

        # check if user already exists
        if self.db_manager.get_user(username):
            return jsonify({'message': 'User already exists'}), 409

        # get hashed password
        hashed_password = self.hashing_manager.get_hash(password)

        # try adding user
        if self.db_manager.add_user(username, hashed_password):
            return jsonify({'message': 'Registration successful'}), 201

        return jsonify({'message': 'Registration failed'}), 500

    def login_attempt(self, username, password):
        # get correct password
        correct_password = self.db_manager.get_password(username)

        # run mitigations
        self.mitigation_runner.run()
        if self.mitigation_runner.result == False:
            # if mitigations declared login invalid return responses
            return self.mitigation_runner.responses[0] # patchy TODO (EA)

        # hash input password
        hashed_password = self.hashing_manager.get_hash(password)

        # check if hashed password == correct password
        if correct_password == hashed_password:
            return jsonify({
                'message': 'Login successful',
            }), 200
        else:
            return jsonify({'message': 'Invalid credentials'}), 401
