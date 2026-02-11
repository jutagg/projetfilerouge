import pymysql
import bcrypt

# Connexion MySQL
conn = pymysql.connect(
    host="localhost",
    user="appuser",
    password="123456",
    database="db",
    charset="utf8mb4",
    cursorclass=pymysql.cursors.DictCursor
)
cur = conn.cursor()

# 1️⃣ Créer la table users si elle n'existe pas
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARBINARY(255) NOT NULL
)
""")
conn.commit()

# 2️⃣ Créer un compte admin hashé
def create_user(email, password):
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    cur.execute("INSERT INTO users (email, password) VALUES (%s, %s)", (email, hashed))
    conn.commit()

# Exemples de comptes
create_user("admin", "admin123")


cur.close()
conn.close()

print("✅ Table users créée et comptes ajoutés !")
