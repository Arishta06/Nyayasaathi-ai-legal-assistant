import sqlite3
import hashlib
import os

# -----------------------------
# Create Database Folder
# -----------------------------

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect("database/users.db", check_same_thread=False)
cursor = conn.cursor()

# -----------------------------
# Create Users Table
# -----------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

conn.commit()

# -----------------------------
# Hash Password
# -----------------------------

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# -----------------------------
# Register User
# -----------------------------

def register_user(username, password):

    try:

        cursor.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            (username, hash_password(password))
        )

        conn.commit()

        return True

    except:

        return False

# -----------------------------
# Login User
# -----------------------------

def login_user(username, password):

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, hash_password(password))
    )

    user = cursor.fetchone()

    return user is not None