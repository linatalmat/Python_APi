"""Routes de Melyssa : conversions et validation du code postal."""

from typing import Any

from fastapi import APIRouter, Query

from app.erreurs import reponse
from app.outils.conversion import (
    celsius_fahrenheit,
    euros_devise,
    kg_livres,
    km_miles,
)
from app.outils.validation import code_postal

router = APIRouter(tags=["Conversion et code postal"])


@router.get("/conversion/celsius-fahrenheit")
def route_celsius_fahrenheit(celsius: float = Query(...)) -> dict[str, Any]:
    """Convertit des degrés Celsius en degrés Fahrenheit."""
    return reponse(celsius_fahrenheit(celsius))


@router.get("/conversion/km-miles")
def route_km_miles(kilometres: float = Query(...)) -> dict[str, Any]:
    """Convertit des kilomètres en miles."""
    return reponse(km_miles(kilometres))


@router.get("/conversion/euros-devise")
def route_euros_devise(
    euros: float = Query(...), taux: float = Query(...)
) -> dict[str, Any]:
    """Convertit un montant en euros au taux de change fourni."""
    return reponse(euros_devise(euros, taux))


@router.get("/conversion/kg-livres")
def route_kg_livres(kilogrammes: float = Query(...)) -> dict[str, Any]:
    """Convertit des kilogrammes en livres."""
    return reponse(kg_livres(kilogrammes))


@router.get("/validation/code-postal")
def route_code_postal(code: str = Query(...)) -> dict[str, Any]:
    """Valide un code postal français à cinq chiffres."""
    if not code_postal(code):
        raise ValueError("Le code postal doit contenir cinq chiffres")
    return reponse(True)
