from .db import get_connection
import pandas as pd

def get_deliveries():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT deliveries.id_delivery AS delivery_id,
               deliveries.address,
               drivers.name AS driver_name,
               status.code AS delivery_status,
               deliveries.eta,
               deliveries.delay_minutes,
               CASE
                   WHEN status.is_failure = 1 THEN 1
                   WHEN deliveries.delay_minutes > 0 THEN 1
                   ELSE 0
               END AS incident,
               deliveries.delivery_date
        FROM deliveries
        JOIN drivers ON deliveries.id_driver = drivers.id_driver
        JOIN status ON deliveries.id_status = status.id_status;
    """),
    rows = cursor.fetchall()
    df = pd.DataFrame(rows)
    conn.close()
    return df
