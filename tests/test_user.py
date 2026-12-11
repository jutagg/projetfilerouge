import bcrypt
from unittest.mock import MagicMock, patch
from models.user import check_user


def fake_connection(row):
    """Fausse connexion : fetchone() renvoie la ligne qu'on lui donne."""
    cursor = MagicMock()
    cursor.fetchone.return_value = row
    cursor.__enter__.return_value = cursor
    conn = MagicMock()
    conn.cursor.return_value = cursor
    return conn


def test_check_user_bon_mot_de_passe():
    hashed = bcrypt.hashpw(b"secret", bcrypt.gensalt())
    with patch("models.user.get_connection", return_value=fake_connection({"password_hash": hashed})):
        assert check_user("a@b.fr", "secret") is True


def test_check_user_mauvais_mot_de_passe():
    hashed = bcrypt.hashpw(b"secret", bcrypt.gensalt())
    with patch("models.user.get_connection", return_value=fake_connection({"password_hash": hashed})):
        assert check_user("a@b.fr", "faux") is False


def test_check_user_email_inconnu():
    with patch("models.user.get_connection", return_value=fake_connection(None)):
        assert check_user("inconnu@b.fr", "secret") is False


def test_check_user_requete_parametree():
    """Anti injection SQL : l'email est passé en paramètre, jamais collé dans la requête."""
    conn = fake_connection(None)
    cursor = conn.cursor.return_value
    attaque = "' OR '1'='1"
    with patch("models.user.get_connection", return_value=conn):
        check_user(attaque, "x")
    sql, params = cursor.execute.call_args[0]
    assert "%s" in sql
    assert attaque not in sql
    assert params == (attaque,)
