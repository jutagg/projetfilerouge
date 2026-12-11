from types import SimpleNamespace
from unittest.mock import patch
from controllers import connexion


def test_login_appelle_check_user():
    with patch("controllers.connexion.check_user", return_value=True) as fake:
        assert connexion.login("a@b.fr", "secret") is True
    fake.assert_called_once_with("a@b.fr", "secret")


def test_logout_vide_la_session():
    session = SimpleNamespace(logged_in=True, username="admin", page="home")
    with patch.object(connexion.st, "session_state", session):
        connexion.logout()
    assert session.logged_in is False
    assert session.username == ""
    assert session.page == "login"
