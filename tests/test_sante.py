from fastapi.testclient import TestClient

from app.erreurs import VERSION
from app.main import app

client = TestClient(app)


def test_route_sante():
    reponse = client.get("/sante")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"statut": "ok"},
        "erreur": None,
        "version": VERSION,
    }
