import os
import signal
import sqlite3
from flask import Flask, request, jsonify, g
from loguru import logger
from server.db_manager import DBManager
from server.sever_backend import ServerBackend
from config import GROUP_SEED, CAPTCHA, MITIGATIONS, MAX_LOGIN_ATTEMPTS

# --- Configuration ---
app = Flask(__name__)
server_backend = ServerBackend()


# --- REST API Endpoints ---

@app.teardown_appcontext
def close_connection(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()


@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    return server_backend.register_user(username, password)


@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    return server_backend.login_attempt(username, password)


@app.route('/login_captcha', methods=['POST'])
def login_captcha():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    captcha_token = data.get('captcha_token')
    is_captcha = server_backend.mitigation_runner.captcha_mitigation

    if captcha_token:
        if is_captcha and is_captcha.validate_token(username, captcha_token):
            DBManager.reset_failed_attempts(username)

    response, status_code = server_backend.login_attempt(username, password)
    message = response.get_json().get('message', '')

    if status_code == 200:
        DBManager.reset_failed_attempts(username)
    elif message == "Invalid credentials":
        DBManager.increment_failed_attempts(username)

    return response, status_code

@app.route('/admin/get_captcha_token', methods=['POST'])
def get_captcha_token():
    data = request.get_json()
    group_seed = data.get('group_seed')
    username = data.get('username')

    if group_seed != GROUP_SEED:  # 411644648 group seed
        return jsonify({'message': 'Invalid GROUP_SEED'}), 403

    if CAPTCHA not in server_backend.mitigation_names:
        return jsonify({'message': 'CAPTCHA mitigation is not active'}), 401

    if not username:
        return jsonify({'message': 'Missing username'}), 401

    #Generate captcha token
    token = server_backend.mitigation_runner.captcha_mitigation.generate_token(username)
    return jsonify({'captcha_token': token}), 200

@app.route('/login_totp', methods=['POST'])
def login_totp():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    totp_code = data.get('totp_code')
    totp_mgr = server_backend.mitigation_runner.totp_mitigation

    if totp_code and totp_mgr.verify_code(totp_code):
        logger.debug(f"Generated TOTP: {totp_code}")
        return server_backend.login_attempt(username, password)

    return jsonify({'message': 'TOTP_REQUIRED'}), 401

@app.route('/save_results', methods=['POST'])
def stop():
    return server_backend.save_results()

# --- Run the App ---
if __name__ == '__main__':
    logger.info(f"Server starting!")

    # init db
    with app.app_context():
        DBManager.init_db()

    # run app
    app.run(debug=True, port=5000)
