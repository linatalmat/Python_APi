"""Point d'entrée FastAPI du projet."""

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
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

app.include_router(routeur_conversion)
app.include_router(routeur_mathematiques)
app.include_router(routeur_texte)
