import os
import signal
import sqlite3
from flask import Flask, request, jsonify, g
from loguru import logger

from server.db_manager import DBManager
from server.sever_backend import ServerBackend
from db_manager import DBManager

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


@app.route('/login_totp', methods=['POST'])
def login_totp():
    data = request.get_json()
    return jsonify({'message': 'Second step not configured or challenge failed'}), 401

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
