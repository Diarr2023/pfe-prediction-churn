from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
import hashlib
import joblib
import pandas as pd

app = FastAPI(
    title="API Prédiction Churn Client - PFE MIAGE Casa",
    description="API REST développée par Mame Awa Yombe DIOME (2026/2027)",
    version="1.0.0"
)

preprocessor = joblib.load("preprocessor_churn.joblib")
model = joblib.load("best_model_churn.joblib")

class LoginRequest(BaseModel):
    username: str
    password: str

class ClientData(BaseModel):
    gender: str = "Female"
    SeniorCitizen: int = 0
    Partner: str = "No"
    Dependents: str = "No"
    tenure: int
    PhoneService: str = "Yes"
    MultipleLines: str = "No"
    InternetService: str = "Fiber optic"
    OnlineSecurity: str = "No"
    OnlineBackup: str = "No"
    DeviceProtection: str = "No"
    TechSupport: str = "No"
    StreamingTV: str = "No"
    StreamingMovies: str = "No"
    Contract: str
    PaperlessBilling: str = "Yes"
    PaymentMethod: str = "Electronic check"
    MonthlyCharges: float
    TotalCharges: float

@app.post("/login")
def login(data: LoginRequest):
    pwd_hash = hashlib.sha256(data.password.encode()).hexdigest()
    conn = sqlite3.connect("churn_pfe.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT username, role FROM Utilisateurs WHERE username = ? AND password_hash = ?",
        (data.username, pwd_hash)
    )
    user = cursor.fetchone()
    conn.close()
    if not user:
        raise HTTPException(status_code=401, detail="Identifiants incorrects")
    return {"message": "Connexion réussie", "username": user[0], "role": user[1]}

@app.post("/predict")
def predict_churn(client: ClientData):
    df_input = pd.DataFrame([client.model_dump()])
    X_processed = preprocessor.transform(df_input)
    proba = float(model.predict_proba(X_processed)[0][1])
    prediction = int(proba >= 0.5)
    risque = "Élevé" if proba >= 0.65 else ("Modéré" if proba >= 0.40 else "Faible")

    conn = sqlite3.connect("churn_pfe.db")
    cursor = conn.cursor()
    cursor.execute(
        """INSERT INTO Predictions (tenure, Contract, MonthlyCharges, probabilite_churn, niveau_risque)
           VALUES (?, ?, ?, ?, ?)""",
        (client.tenure, client.Contract, client.MonthlyCharges, round(proba, 4), risque)
    )
    conn.commit()
    conn.close()

    return {
        "churn_prediction": prediction,
        "probabilite_churn_pct": round(proba * 100, 2),
        "niveau_risque": risque
    }
