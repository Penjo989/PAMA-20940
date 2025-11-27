import sqlite3
from flask import Flask, request, jsonify

# --- Configuration ---
app = Flask(__name__)
DATABASE = 'users.db'


# --- Database Setup ---

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with app.app_context():
        db = get_db()
        # Using a generic 'config' column to hold non-password user settings.
        db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL, 
                user_config TEXT 
            );
        ''')
        db.commit()


# Run this once to create the database file and table
init_db()


# --- Utility Functions ---

def get_user(username):
    db = get_db()
    user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    return user


# --- REST API Endpoints ---

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    initial_user_config = None  # A neutral starting value

    if not username or not password:
        return jsonify({'message': 'Missing data'}), 400

    if get_user(username):
        return jsonify({'message': 'User already exists'}), 409

    try:
        db = get_db()
        # Storing plain text password and generic config
        db.execute(
            "INSERT INTO users (username, password, user_config) VALUES (?, ?, ?)",
            (username, password, initial_user_config)
        )
        db.commit()
        return jsonify({'message': 'Registration successful'}), 201
    except Exception as e:
        return jsonify({'message': 'Registration failed', 'error': str(e)}), 500


@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = get_user(username)
    success = False

    if user:
        if user['password'] == password:
            success = True

    if success:
        # Check if the generic config is present to indicate a second step is needed
        return jsonify({
            'message': 'Login successful',
            'second_step_required': user['user_config'] is not None
        }), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401


@app.route('/login_totp', methods=['POST'])
def login_totp():
    data = request.get_json()
    username = data.get('username')
    token = data.get('totp_token')

    user = get_user(username)
    success = False

    # Check if a user exists and has some configuration set
    if user and user['user_config'] is not None:
        # A simple placeholder check that you will replace later
        if token == '123456':
            success = True

    if success:
        return jsonify({'message': 'Authentication successful'}), 200
    else:
        return jsonify({'message': 'Invalid token or second step not configured'}), 401


# --- Run the App ---
if __name__ == '__main__':
    print(f"Server starting. Using DB: {DATABASE}")
    init_db()
    app.run(debug=True, port=5000)