"""Point d'entrée FastAPI du projet."""

from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.erreurs import (
    VERSION,
    gerer_erreur_http,
    gerer_erreur_valeur,
    gerer_erreur_validation,
    reponse,
)
from app.routes.conversion import router as routeur_conversion
from app.routes.mathematiques import router as routeur_mathematiques
from app.routes.texte import router as routeur_texte

from app.outils.texte import est_palindrome, compter_voyelles, inverser, est_mdp_robuste
from app.outils.math import factorielle
from app.outils.conversion import celsius_vers_fahrenheit
from app.outils.validation import est_email_valide

app = FastAPI(
    title="Mini API Python",
    description="API d'exercices de conversion, de mathématiques, de texte et de validation.",
    version=VERSION,
)

app.add_exception_handler(RequestValidationError, gerer_erreur_validation)
app.add_exception_handler(ValueError, gerer_erreur_valeur)
app.add_exception_handler(StarletteHTTPException, gerer_erreur_http)


@app.get("/sante", tags=["Santé"])
def route_sante() -> dict:
    """Indique que l'API répond."""
    return reponse({"statut": "ok"})


class RequeteLot(BaseModel):
    operation: str
    valeurs: list[Any] = Field(min_length=1)


OPERATIONS = {
    "palindrome": (est_palindrome, str),
    "voyelles": (compter_voyelles, str),
    "inverser": (inverser, str),
    "mdp-robuste": (est_mdp_robuste, str),
    "factorielle": (factorielle, int),
    "celsius-fahrenheit": (celsius_vers_fahrenheit, (int, float)),
    "email-valide": (est_email_valide, str),
}


def type_correct(valeur, type_attendu):
    if isinstance(valeur, bool):
        return False
    return isinstance(valeur, type_attendu)


@app.post("/lot", tags=["Lot"])
def route_lot(requete: RequeteLot) -> dict:
    """Applique une opération à une liste de valeurs."""
    
    if requete.operation not in OPERATIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Opération inconnue : {requete.operation}"
        )

    fonction, type_attendu = OPERATIONS[requete.operation]
    resultats = []

    for valeur in requete.valeurs:
        if not type_correct(valeur, type_attendu):
            resultats.append({"valeur": valeur, "erreur": "Type de valeur invalide"})
            continue
        try:
            resultats.append({"valeur": valeur, "resultat": fonction(valeur)})
        except ValueError as erreur:
            resultats.append({"valeur": valeur, "erreur": str(erreur)})

    return reponse({"operation": requete.operation, "resultats": resultats})


app.include_router(routeur_conversion)
app.include_router(routeur_mathematiques)
app.include_router(routeur_texte)
