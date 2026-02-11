import pymysql

def get_connection():
    return pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="appuser",
        password="123456",
        database="db",
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
