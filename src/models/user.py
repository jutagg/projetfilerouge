import bcrypt
from .db import get_connection


def check_user(email, password):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT password_hash FROM users WHERE email=%s", (email,))
            result = cursor.fetchone()
            if not result:
                return False
            hashed = result["password_hash"] 
            return bcrypt.checkpw(password.encode(), hashed)
    finally:
        conn.close()
