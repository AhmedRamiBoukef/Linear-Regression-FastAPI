# Linear Regression FastAPI API

Ce projet est une **API FastAPI simple** qui expose un modèle **scikit-learn (LinearRegression)**.
Le modèle apprend une relation linéaire très simple :

> **y = 2x**

L’objectif du projet est :
- exposer un modèle ML via FastAPI
- gérer la validation des entrées
- écrire des tests unitaires et des tests d’intégration

---

## Structure du projet

```
.
├── main.py
├── requirements.txt
├── README.md
└── tests
    ├── test_unit_model.py
    └── test_integration_api.py
```

---

## Endpoints

### GET /health
Vérifie que l’API fonctionne.

Réponse :
```json
{ "status": "ok" }
```

---

### POST /predict
Calcule `y` à partir de `x`.

Request :
```json
{ "x": 5 }
```

Response :
```json
{ "y": 10 }
```

Codes possibles :
- 200 : OK
- 422 : erreur de validation
- 400 : valeur non finie (NaN / Inf)
- 500 : erreur interne

---

## Installation

### Créer un environnement virtuel

Linux / macOS :
```bash
python -m venv .venv
source .venv/bin/activate
```

Windows :
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

---

### Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## Lancer l’API

```bash
uvicorn main:app --reload
```

- API : http://localhost:8000
- Documentation Swagger : http://localhost:8000/docs

---

## Tests

### Tests unitaires
```bash
pytest tests/test_unit_model.py
```

### Tests d’intégration
```bash
pytest tests/test_integration_api.py
```

### Tous les tests
```bash
pytest -q
```

---