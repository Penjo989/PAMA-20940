import sqlite3

from config import *
from flask import g, jsonify
from loguru import logger

class DBManager:
    """
    Class that handles db workings of the flask server
    """
    @classmethod
    def init_db(cls):
        db = cls.get_db()
        db.execute('''
                   CREATE TABLE IF NOT EXISTS users (
                    username TEXT PRIMARY KEY,
                    password TEXT NOT NULL,
                    failed_attempts INTEGER DEFAULT 0);
                   ''')
        db.commit()

    @classmethod
    def get_db(cls):
        if 'db' not in g:
            g.db = sqlite3.connect(DATABASE, detect_types=sqlite3.PARSE_DECLTYPES)
        g.db.row_factory = sqlite3.Row

        return g.db

    @classmethod
    def close_db(cls):
        db = g.pop('db', None)

        if db is not None:
            db.close()

    @classmethod
    def get_password(cls, username):
        user = cls.get_user(username)

        if not user:
            logger.error('User not found')
            return None

        return user['password']

    @classmethod
    def add_user(cls, username, password):
        try:
            db = cls.get_db()
            db.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            db.commit()
            logger.success(f'User {username} added successfully')
            return True

        except Exception as e:
            logger.error("Adding user failed", e)
            return False
    @classmethod
    def get_user(cls, username):
        db = cls.get_db()
        user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        return user

#Section for CAPTCHA
    @classmethod
    def increment_failed_attempts(cls, username):
        db = cls.get_db()
        db.execute(
            "UPDATE users SET failed_attempts = failed_attempts + 1 WHERE username = ?",
            (username,)
        )
        db.commit()

    @classmethod
    def reset_failed_attempts(cls, username):
        db = cls.get_db()
        db.execute(
            "UPDATE users SET failed_attempts = 0 WHERE username = ?",
            (username,)
        )
        db.commit()

    @classmethod
    def get_failed_attempts(cls, username):
        user = cls.get_user(username)
        if not user:
            logger.error('User not found')
            return 0

        return user['failed_attempts']
