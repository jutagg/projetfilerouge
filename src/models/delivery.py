from .db import get_connection
import pandas as pd

def get_deliveries():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM deliveries;")
    rows = cursor.fetchall()
    df = pd.DataFrame(rows)
    conn.close()
    return df
