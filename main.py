from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from sklearn.linear_model import LinearRegression
import math


# ----------------------------
# Données d'entraînement
# ----------------------------
X_train = [[1], [2], [3], [4]]
y_train = [2, 4, 6, 8]

# ----------------------------
# Modèle (entraîné directement)
# ----------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# ----------------------------
# Création de l'application FastAPI
# ----------------------------
app = FastAPI(title="Linear Regression API")


# ----------------------------
# Schémas 
# ----------------------------
class PredictRequest(BaseModel):
    x: float = Field(
        ...,
        description="Valeur d'entrée",
        json_schema_extra={"example": 5.0},
    )


class PredictResponse(BaseModel):
    y: float


# ----------------------------
# Healthcheck
# ----------------------------
@app.get("/health")
def get_health():
    """
    Healthcheck simple : l'API fonctionne et le modèle est prêt
    """
    return {"status": "ok"}


# ----------------------------
# Predict
# ----------------------------
@app.post("/predict", response_model=PredictResponse)
def predict(payload: PredictRequest):
    """
    Reçoit {"x": float} et retourne {"y": float}
    """
    # Validation : éviter NaN / Inf
    if math.isnan(payload.x) or math.isinf(payload.x):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="x must be a finite number (not NaN/Inf)",
        )

    y_pred = float(model.predict([[payload.x]])[0])

    # Safety check
    if math.isnan(y_pred) or math.isinf(y_pred):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Model returned a non-finite prediction",
        )

    return {"y": y_pred}
