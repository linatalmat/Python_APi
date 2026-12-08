import pytest

from app.outils.validation import code_postal, email_valide


def test_email_valide_normal():
    assert email_valide("test@example.com") is True


def test_email_valide_limite():
    assert email_valide("a@b.co") is True


def test_email_valide_erreur():
    with pytest.raises(ValueError):
        email_valide("")


def test_code_postal_normal():
    assert code_postal("75001") is True


def test_code_postal_limite():
    assert code_postal("7500") is False
    assert code_postal("750011") is False


def test_code_postal_erreur():
    with pytest.raises(ValueError):
        code_postal(75001)
