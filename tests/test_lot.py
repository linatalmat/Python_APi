from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def trouver_resultats(donnees):
    """Cherche la liste 'resultats' dans la réponse, quel que soit le format commun."""
    if isinstance(donnees, dict):
        if "resultats" in donnees:
            return donnees["resultats"]
        for valeur in donnees.values():
            trouve = trouver_resultats(valeur)
            if trouve is not None:
                return trouve
    return None


def test_lot_valide():
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5]})
    assert reponse.status_code == 200
    resultats = trouver_resultats(reponse.json())
    assert resultats == [
        {"valeur": 3, "resultat": 6},
        {"valeur": 5, "resultat": 120},
    ]


def test_lot_avec_valeur_invalide():
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5, -1]})
    assert reponse.status_code == 200
    resultats = trouver_resultats(reponse.json())
    assert resultats[0]["resultat"] == 6
    assert resultats[1]["resultat"] == 120
    assert "erreur" in resultats[2]


def test_lot_operation_inconnue():
    reponse = client.post("/lot", json={"operation": "nimportequoi", "valeurs": [3]})
    assert reponse.status_code == 400
