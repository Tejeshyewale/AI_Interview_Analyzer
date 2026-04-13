import sqlite3
import hashlib
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.db")

conn   = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()


def _hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def create_tables():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS results (
            username  TEXT NOT NULL,
            question  TEXT,
            answer    TEXT,
            score     INTEGER,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()


def add_user(username: str, password: str) -> bool:
    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, _hash(password))
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False


def login_user(username: str, password: str):
    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, _hash(password))
    )
    return cursor.fetchone()


def save_result(username: str, question: str, answer: str, score: int):
    cursor.execute(
        "INSERT INTO results (username, question, answer, score) VALUES (?,?,?,?)",
        (username, question, answer, score)
    )
    conn.commit()


def get_user_results(username: str):
    cursor.execute(
        "SELECT username, question, answer, score FROM results WHERE username=? ORDER BY timestamp",
        (username,)
    )
    return cursor.fetchall()