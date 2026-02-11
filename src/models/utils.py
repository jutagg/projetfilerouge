# utils.py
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
    cur.execute("INSERT INTO users (email, password) VALUES (%s, %s)", (email, hashed))
    conn.commit()
    cur.close()
    conn.close()


def check_user(email, password):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT password FROM users WHERE email=%s", (email,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if not row:
        return False
    return bcrypt.checkpw(password.encode("utf-8"), row['password'])


def import_deliveries(excel_path):
    df = pd.read_excel(excel_path)
    conn = get_conn()
    cur = conn.cursor()
    for _, row in df.iterrows():
        cur.execute("""
        REPLACE INTO deliveries (delivery_id,address,driver_name,driver_status,delivery_status,eta,delay_minutes,incident)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """, (
            row['delivery_id'], row['address'], row['driver_name'], row['driver_status'],
            row['delivery_status'], row['eta'], row['delay_minutes'], row['incident']
        ))
    conn.commit()
    cur.close()
    conn.close()
