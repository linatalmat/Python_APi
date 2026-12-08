from fastapi.testclient import TestClient

from app.erreurs import VERSION
from app.erreurs import reponse as reponse_succes
from app.main import app

client = TestClient(app)


def test_erreur_de_valeur_retourne_400():
    reponse = client.get("/conversion/km-miles?kilometres=-1")
    assert reponse.status_code == 400
    assert "kilometres" in reponse.json()["erreur"]


def test_parametre_manquant_retourne_400():
    reponse = client.get("/conversion/euros-devise?euros=10")
    assert reponse.status_code == 400
    assert reponse.json()["erreur"] == "Paramètre manquant ou invalide"


def test_parametre_mal_type_retourne_400():
    reponse = client.get("/conversion/celsius-fahrenheit?celsius=abc")
    assert reponse.status_code == 400
    assert reponse.json()["erreur"] == "Paramètre manquant ou invalide"


def test_erreur_au_format_commun():
    reponse = client.get("/conversion/km-miles?kilometres=-1")
    corps = reponse.json()
    assert corps["resultat"] is None
    assert corps["version"] == VERSION


def test_route_inconnue_retourne_404_au_format_commun():
    reponse = client.get("/route-qui-n-existe-pas")
    assert reponse.status_code == 404
    assert reponse.json() == {"resultat": None, "erreur": "Not Found", "version": VERSION}


def test_reponse_de_succes():
    assert reponse_succes(42) == {"resultat": 42, "erreur": None, "version": VERSION}
