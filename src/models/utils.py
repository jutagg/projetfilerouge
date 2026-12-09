import pymysql
import bcrypt
import os
import pandas as pd

def get_conn():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD", "123456"),
        database=os.getenv("DB_NAME", "db"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )


def create_user(email, password):
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO users (email, password_hash, id_role) VALUES (%s, %s, (SELECT id_role FROM roles WHERE label = 'user'))", (email, hashed))
    conn.commit()
    cur.close()
    conn.close()


def check_user(email, password):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT password_hash FROM users WHERE email=%s", (email,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if not row:
        return False
    return bcrypt.checkpw(password.encode("utf-8"), row['password_hash'])