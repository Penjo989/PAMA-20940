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
        db = sqlite3.connect(DATABASE)
        db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL
            );
        ''')
        db.commit()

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

    if not username or not password:
        return jsonify({'message': 'Missing data'}), 400

    if get_user(username):
        return jsonify({'message': 'User already exists'}), 409

    try:
        db = get_db()
        db.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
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
        return jsonify({
            'message': 'Login successful',
            'second_step_required': False
        }), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401


@app.route('/login_totp', methods=['POST'])
def login_totp():
    data = request.get_json()
    return jsonify({'message': 'Second step not configured or challenge failed'}), 401


# --- Run the App ---
if __name__ == '__main__':
    print(f"Server starting. Using DB: {DATABASE}")
    init_db()
    app.run(debug=True, port=5000)