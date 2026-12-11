from unittest.mock import patch
from models.db import get_connection


def test_get_connection_lit_les_variables_d_environnement(monkeypatch):
    monkeypatch.setenv("DB_HOST", "monhote")
    monkeypatch.setenv("DB_PORT", "3307")
    monkeypatch.setenv("DB_USER", "toto")
    monkeypatch.setenv("DB_PASSWORD", "secret")
    monkeypatch.setenv("DB_NAME", "mabase")
    with patch("models.db.pymysql.connect") as connect:
        get_connection()
    kwargs = connect.call_args.kwargs
    assert kwargs["host"] == "monhote"
    assert kwargs["port"] == 3307
    assert kwargs["user"] == "toto"
    assert kwargs["password"] == "secret"
    assert kwargs["database"] == "mabase"
