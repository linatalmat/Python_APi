# Mini API Python

[![CI](https://github.com/linatalmat/Python_APi/actions/workflows/ci.yml/badge.svg)](https://github.com/linatalmat/Python_APi/actions/workflows/ci.yml)

API FastAPI de petits outils : mathématiques, texte, conversions et validation.

## Installation

Python 3.12 recommandé.

```bash
git clone https://github.com/linatalmat/Python_APi.git
cd Python_APi
python3 -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Lancement

En local :

```bash
uvicorn app.main:app --reload
```

Avec Docker :

```bash
docker build -t mini-api .
docker run -p 8000:8000 mini-api
```

L'API répond sur http://localhost:8000 et sa documentation interactive est sur http://localhost:8000/docs.

## Utilisation

Toutes les routes sont en `GET` et renvoient le même format :

```json
{"resultat": 120, "erreur": null, "version": "1.1.0"}
```

En cas d'erreur, `resultat` vaut `null`, `erreur` contient le message et le code HTTP reste le bon (400 pour une entrée invalide, 404 pour une route inconnue) :

```json
{"resultat": null, "erreur": "n doit être positif", "version": "1.1.0"}
```

| Module | Route | Exemple |
|---|---|---|
| Santé | `/sante` | `/sante` |
| Math | `/factorielle/{n}` | `/factorielle/5` |
| Math | `/est-premier/{n}` | `/est-premier/7` |
| Math | `/pgcd/{a}/{b}` | `/pgcd/12/8` |
| Texte | `/texte/palindrome?texte=` | `/texte/palindrome?texte=kayak` |
| Texte | `/texte/voyelles?texte=` | `/texte/voyelles?texte=bonjour` |
| Texte | `/texte/inverser?texte=` | `/texte/inverser?texte=bonjour` |
| Texte | `/texte/mot-de-passe?mot_de_passe=` | `/texte/mot-de-passe?mot_de_passe=David@12` |
| Conversion | `/conversion/celsius-fahrenheit?celsius=` | `/conversion/celsius-fahrenheit?celsius=20` |
| Conversion | `/conversion/km-miles?kilometres=` | `/conversion/km-miles?kilometres=10` |
| Conversion | `/conversion/euros-devise?euros=&taux=` | `/conversion/euros-devise?euros=10&taux=1.1` |
| Conversion | `/conversion/kg-livres?kilogrammes=` | `/conversion/kg-livres?kilogrammes=10` |
| Validation | `/email-valide/{email}` | `/email-valide/test@example.com` |
| Validation | `/validation/code-postal?code=` | `/validation/code-postal?code=75001` |

```bash
curl http://localhost:8000/factorielle/5
# {"resultat":120,"erreur":null,"version":"1.1.0"}
```

## Tests

```bash
ruff check .
pytest -v --cov=app --cov-fail-under=80
```

La CI (GitHub Actions) lance ces deux commandes à chaque push et pull request.

## Déploiement

Pousser un tag de version publie l'image Docker sur `ghcr.io` :

```bash
git tag v1.0.0
git push origin v1.0.0
```

## Contribuer

On suit **GitHub Flow** :

1. Une tâche = une issue = une branche, créée depuis `main` à jour : `type/numéro-description` (ex. `feat/12-factorielle`).
2. Commits atomiques au format [Conventional Commits](https://www.conventionalcommits.org/fr/) : `feat(math): ajoute pgcd`.
3. Pull request vers `main` (le modèle se remplit tout seul), CI verte et au moins une approbation.
4. Merge, puis suppression de la branche.

Personne ne pousse directement sur `main`.

## Structure

```
app/
├── main.py          # application FastAPI, route /sante
├── erreurs.py       # gestion commune des erreurs 400
├── outils/          # fonctions métier (un fichier par module)
└── routes/          # routes FastAPI (un fichier par module)
tests/               # un fichier de test par fichier de code
```

## Équipe

| Membre | Module |
|---|---|
| Lina Talmat ([@linatalmat](https://github.com/linatalmat)) | Mathématiques et e-mail |
| Melyssa Bertille ([@melssbl92](https://github.com/melssbl92)) | Conversions et code postal |
| David Eykerman | Texte et mot de passe |

## Licence

[MIT](LICENSE)
