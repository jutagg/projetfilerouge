from unittest.mock import MagicMock, patch
import pandas as pd
from models.delivery import get_deliveries

COLONNES = ["delivery_id", "address", "driver_name", "delivery_status",
            "eta", "delay_minutes", "incident", "delivery_date"]

LIGNES = [
    dict(zip(COLONNES, [1, "1 Rue A", "Driver 1", "livré", "10:00", 0, 0, "2026-02-11"])),
    dict(zip(COLONNES, [2, "2 Rue B", "Driver 2", "échec", "11:30", 25, 1, "2026-02-12"])),
]


def faux_conn(rows):
    cursor = MagicMock()
    cursor.fetchall.return_value = rows
    conn = MagicMock()
    conn.cursor.return_value = cursor
    return conn, cursor


def test_get_deliveries_renvoie_un_dataframe():
    conn, _ = faux_conn(LIGNES)
    with patch("models.delivery.get_connection", return_value=conn):
        df = get_deliveries()
    assert isinstance(df, pd.DataFrame)
    assert list(df.columns) == COLONNES
    assert len(df) == 2


def test_get_deliveries_utilise_les_jointures():
    conn, cursor = faux_conn(LIGNES)
    with patch("models.delivery.get_connection", return_value=conn):
        get_deliveries()
    sql = cursor.execute.call_args[0][0]
    assert "JOIN drivers" in sql
    assert "JOIN status" in sql


def test_get_deliveries_ferme_la_connexion():
    conn, _ = faux_conn(LIGNES)
    with patch("models.delivery.get_connection", return_value=conn):
        get_deliveries()
    conn.close.assert_called_once()
