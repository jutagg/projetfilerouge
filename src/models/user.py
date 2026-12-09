import pymysql
import bcrypt

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="appuser",
        password="123456",
        database="db"
    )

def check_user(email, password):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT password_hash FROM users WHERE email=%s", (email,))
            result = cursor.fetchone()
            if not result:
                return False
            hashed = result[0] 
            return bcrypt.checkpw(password.encode(), hashed)
    finally:
        conn.close()
