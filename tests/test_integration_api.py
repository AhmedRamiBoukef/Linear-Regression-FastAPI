"""
Tests d’intégration : on teste l’API complète via HTTP

On vérifie :
- Le bon fonctionnement de l’endpoint /health
- Le bon fonctionnement de l’endpoint /predict (logique y = 2x)
- La validation (422 si payload invalide)
"""

from fastapi.testclient import TestClient
from main import app


def test_health_endpoint_ok():
    """
    Vérifie que /health répond correctement.
    """
    with TestClient(app) as client:
        r = client.get("/health")
        assert r.status_code == 200

        data = r.json()
        assert data["status"] == "ok"


def test_predict_ok_y_equals_2x():
    """
    Vérifie que /predict retourne bien y = 2x
    Exemple: x = 5 => y = 10
    """
    with TestClient(app) as client:
        r = client.post("/predict", json={"x": 5})
        assert r.status_code == 200

        data = r.json()
        assert "y" in data
        assert data["y"] == 10.0


def test_predict_validation_error_missing_x():
    """
    Vérifie que l'API renvoie 422 si 'x' est absent du body JSON
    """
    with TestClient(app) as client:
        r = client.post("/predict", json={})
        assert r.status_code == 422


def test_predict_validation_error_wrong_type():
    """
    Vérifie que l'API renvoie 422 si x n'est pas un float/int
    """
    with TestClient(app) as client:
        r = client.post("/predict", json={"x": "abc"})
        assert r.status_code == 422
