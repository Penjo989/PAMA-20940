import sqlite3
from flask import Flask, request, jsonify

# --- Configuration ---
app = Flask(__name__)
DATABASE = 'users.db'

# --- Database Setup ---

def get_db():
    """Returns a connection to the database."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database schema with only username and password."""
    with app.app_context():
        db = get_db()
        # ABSOLUTE MINIMAL SCHEMA: only required data fields
        db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL
            );
        ''')
        db.commit()


# Run this once to create the database file and table
init_db()


# --- Utility Functions ---

def get_user(username):
    """Retrieves a user by username."""
    db = get_db()
    user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    return user


# --- REST API Endpoints ---

@app.route('/register', methods=['POST'])
def register():
    """Endpoint for user registration."""
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'message': 'Missing data'}), 400

    if get_user(username):
        return jsonify({'message': 'User already exists'}), 409

    try:
        db = get_db()
        # Storing plain text password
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
    """Endpoint for standard password login."""
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = get_user(username)
    success = False

    if user:
        # PLAIN TEXT password check (zero security)
        if user['password'] == password:
            success = True

    if success:
        # With no config, we assume no second step is required.
        return jsonify({
            'message': 'Login successful',
            'second_step_required': False
        }), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401


@app.route('/login_totp', methods=['POST'])
def login_totp():
    """
    Endpoint for the second factor (TOTP) step.
    This is currently non-functional as it requires data that doesn't exist.
    """
    data = request.get_json()
    # Since we have no user config, we assume the second step is never configured.
    return jsonify({'message': 'Second step not configured or challenge failed'}), 401


# --- Run the App ---
if __name__ == '__main__':
    print(f"Server starting. Using DB: {DATABASE}")
    init_db()
    app.run(debug=True, port=5000)