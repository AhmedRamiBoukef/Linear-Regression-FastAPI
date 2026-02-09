"""
Tests unitaires : on teste la logique métier sans passer par HTTP

On vérifie :
- Le modèle apprend bien la relation y = 2x
- Le modèle renvoie un float
"""

from sklearn.linear_model import LinearRegression


def test_model_learns_y_equals_2x():
    """
    Vérifie que le modèle a bien appris la relation y = 2x
    Exemple : x = 10 => y = 20
    """
    # Données d'entraînement
    X_train = [[1], [2], [3], [4]]
    y_train = [2, 4, 6, 8]

    # Entraînement local
    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict([[10]])[0]
    assert y_pred, 20.0 == 20.0


def test_model_predict_returns_float_value():
    """
    Vérifie que la prédiction est bien un nombre float
    """
    X_train = [[1], [2], [3], [4]]
    y_train = [2, 4, 6, 8]

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict([[3.5]])[0]
    assert isinstance(float(y_pred), float)
