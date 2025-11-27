import requests
import json
import os

# --- Configuration ---
SERVER_URL = "http://127.0.0.1:5000"
REGISTER_ENDPOINT = f"{SERVER_URL}/register"
DATASET_FILE = "users_dataset.json"

# Define your 30 test users here (10 weak, 10 medium, 10 strong)
# Note: For the zero-security phase, these are stored as plain text on the server!
TEST_USERS = [
    # Weak Passwords (e.g., common words, short strings)
    {"username": "user_weak_01", "password": "password", "category": "weak"},
    {"username": "user_weak_02", "password": "123456", "category": "weak"},
    {"username": "user_weak_03", "password": "qwerty", "category": "weak"},
    {"username": "user_weak_04", "password": "team", "category": "weak"},
    {"username": "user_weak_05", "password": "summer", "category": "weak"},
    {"username": "user_weak_06", "password": "admin1", "category": "weak"},
    {"username": "user_weak_07", "password": "iloveyou", "category": "weak"},
    {"username": "user_weak_08", "password": "soccer", "category": "weak"},
    {"username": "user_weak_09", "password": "dog123", "category": "weak"},
    {"username": "user_weak_10", "password": "user123", "category": "weak"},

    # Medium Passwords (e.g., 8-12 chars, mixed case, no symbols)
    {"username": "user_medium_01", "password": "MySecretWord", "category": "medium"},
    {"username": "user_medium_02", "password": "BlueCar99", "category": "medium"},
    {"username": "user_medium_03", "password": "Chicago2024", "category": "medium"},
    {"username": "user_medium_04", "password": "MountainView", "category": "medium"},
    {"username": "user_medium_05", "password": "CodingIsFun", "category": "medium"},
    {"username": "user_medium_06", "password": "AprilShower", "category": "medium"},
    {"username": "user_medium_07", "password": "GreatGame77", "category": "medium"},
    {"username": "user_medium_08", "password": "FastPython", "category": "medium"},
    {"username": "user_medium_09", "password": "LaptopPro", "category": "medium"},
    {"username": "user_medium_10", "password": "KeyBoard101", "category": "medium"},

    # Strong Passwords (e.g., >12 chars, mixed case, numbers, symbols)
    {"username": "user_strong_01", "password": "P@ssw0rd123!A", "category": "strong"},
    {"username": "user_strong_02", "password": "Zz$XyY987&", "category": "strong"},
    {"username": "user_strong_03", "password": "R3d^Dr@g0n_K1ng", "category": "strong"},
    {"username": "user_strong_04", "password": "G00d_LuCk^2024", "category": "strong"},
    {"username": "user_strong_05", "password": "C0mpl3x*P@thW@y", "category": "strong"},
    {"username": "user_strong_06", "password": "W1nt3r_SnoW!", "category": "strong"},
    {"username": "user_strong_07", "password": "!Secure*F1le%", "category": "strong"},
    {"username": "user_strong_08", "password": "D!g!tal_Fr33d0m#", "category": "strong"},
    {"username": "user_strong_09", "password": "M1dNiTe_D!scO@", "category": "strong"},
    {"username": "user_strong_10", "password": "H@ckPr00f_S3rv3r", "category": "strong"},
]


def provision_users():
    """
    Registers all test users with the Flask server via the API.
    """
    print(f"--- Provisioning {len(TEST_USERS)} Test Users ---")

    successful_users = []

    for user_data in TEST_USERS:
        payload = {
            "username": user_data["username"],
            "password": user_data["password"]
        }

        try:
            response = requests.post(REGISTER_ENDPOINT, json=payload, timeout=5)

            if response.status_code == 201:
                print(f"✅ Success: {user_data['username']} ({user_data['category']})")
                successful_users.append(user_data)
            elif response.status_code == 409:
                print(f"⚠️ Exists: {user_data['username']} already registered.")
                successful_users.append(user_data)
            else:
                print(f"❌ Failed: {user_data['username']} - Status {response.status_code}. Response: {response.text}")

        except requests.exceptions.ConnectionError:
            print(f"\nFATAL ERROR: Could not connect to the server at {SERVER_URL}.")
            print("Please ensure 'server.py' is running before executing this script.")
            return

    # Save the successful user data (usernames/passwords/categories) to a JSON file
    # This is necessary for the Attacker script to know which credentials to try.
    with open(DATASET_FILE, 'w') as f:
        json.dump(successful_users, f, indent=4)

    print(f"\n--- Provisioning Complete ---")
    print(f"Successfully registered/verified {len(successful_users)} users.")
    print(f"Dataset saved to '{DATASET_FILE}'.")


if __name__ == "__main__":
    if not os.path.exists(DATASET_FILE):
        print(f"Warning: {DATASET_FILE} does not exist. It will be created now.")

    provision_users()