"""Format de réponse commun et gestion des erreurs HTTP de l'API.

Toutes les routes renvoient le même format :

    {"resultat": ..., "erreur": null, "version": "1.1.0"}

En cas d'erreur, ``resultat`` vaut ``None`` et ``erreur`` contient le message.
Le code HTTP reste le bon (200, 400, 404...).
"""

from typing import Any

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

VERSION = "1.1.0"


def reponse(resultat: Any) -> dict[str, Any]:
    """Construit une réponse de succès au format commun."""
    return {"resultat": resultat, "erreur": None, "version": VERSION}


def reponse_erreur(message: str, status_code: int = 400) -> JSONResponse:
    """Construit une réponse d'erreur au format commun."""
    return JSONResponse(
        status_code=status_code,
        content={"resultat": None, "erreur": message, "version": VERSION},
    )


async def gerer_erreur_validation(
    request: Request, erreur: RequestValidationError
) -> JSONResponse:
    """Renvoie les erreurs de paramètres et de typage avec le statut 400."""
    return reponse_erreur("Paramètre manquant ou invalide")


async def gerer_erreur_valeur(request: Request, erreur: ValueError) -> JSONResponse:
    """Renvoie les erreurs de validation métier avec le statut 400."""
    return reponse_erreur(str(erreur))


async def gerer_erreur_http(
    request: Request, erreur: StarletteHTTPException
) -> JSONResponse:
    """Renvoie les erreurs HTTP (404, 405...) au format commun."""
    return reponse_erreur(str(erreur.detail), erreur.status_code)
