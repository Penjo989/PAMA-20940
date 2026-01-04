import requests
import json
import os

# --- Configuration ---
SERVER_URL = "http://127.0.0.1:5000"
REGISTER_ENDPOINT = f"{SERVER_URL}/register"
DATASET_FILE = "users.json"

TEST_USERS = [
    # Weak Passwords (common words, short strings)
    {"username": "user_weak_01", "password": "password", "category": "weak"},
    {"username": "user_weak_02", "password": "123456", "category": "weak"},
    {"username": "user_weak_03", "password": "qwerty", "category": "weak"},
    {"username": "user_weak_04", "password": "team", "category": "weak"},
    {"username": "user_weak_05", "password": "summer", "category": "weak"},
    {"username": "user_weak_06", "password": "admin1", "category": "weak"},
    {"username": "user_weak_07", "password": "iloveyou", "category": "weak"},
    {"username": "user_weak_08", "password": "soccer", "category": "weak"},
    {"username": "user_weak_09", "password": "lovelovelove", "category": "weak"},
    {"username": "user_weak_10", "password": "88888888", "category": "weak"},

    # Medium Passwords (8-12 chars, mixed case, no symbols)
    {"username": "user_medium_01", "password": "411644648", "category": "medium"},
    {"username": "user_medium_02", "password": "Global123@", "category": "medium"},
    {"username": "user_medium_03", "password": "Abc@1234", "category": "medium"},
    {"username": "user_medium_04", "password": "MountainView", "category": "medium"},
    {"username": "user_medium_05", "password": "damian123", "category": "medium"},
    {"username": "user_medium_06", "password": "1q2w3e4r5t", "category": "medium"},
    {"username": "user_medium_07", "password": "Groupd2013", "category": "medium"},
    {"username": "user_medium_08", "password": "123qweasd", "category": "medium"},
    {"username": "user_medium_09", "password": "Kapler123", "category": "medium"},
    {"username": "user_medium_10", "password": "KeyBoard101", "category": "medium"},

    # Strong Passwords (>10 chars, mixed case, numbers, symbols)
    {"username": "user_strong_01", "password": "12345678901", "category": "strong"},
    {"username": "user_strong_02", "password": "l1qoH9wq2U", "category": "strong"},
    {"username": "user_strong_03", "password": "R3d^Dr@g0n_K1ng", "category": "strong"},
    {"username": "user_strong_04", "password": "G00d_LuCk^2024", "category": "strong"},
    {"username": "user_strong_05", "password": "q1w2e3r4t5y6u7", "category": "strong"},
    {"username": "user_strong_06", "password": "W1nt3r_SnoW!", "category": "strong"},
    {"username": "user_strong_07", "password": "!Secure*F1le%", "category": "strong"},
    {"username": "user_strong_08", "password": "D!g!tal_Fr33d0m#", "category": "strong"},
    {"username": "user_strong_09", "password": "M1dNiTe_D!scO@", "category": "strong"},
    {"username": "user_strong_10", "password": "H@ckPr00f_S3rv3r", "category": "strong"},
]


def provision_users():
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


    print(f"\n--- Provisioning Complete ---")
    print(f"Successfully registered/verified {len(successful_users)} users.")


if __name__ == "__main__":
    provision_users()