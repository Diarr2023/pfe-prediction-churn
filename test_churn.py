import os
import sqlite3
import joblib
import pandas as pd
from fastapi.testclient import TestClient
from api_churn import app

client = TestClient(app)

def test_fichiers_modele_presents():
    base_dir = "Projet Jira" if os.path.exists("Projet Jira/best_model_churn.joblib") else "."
    assert os.path.exists(os.path.join(base_dir, "best_model_churn.joblib"))
    assert os.path.exists(os.path.join(base_dir, "preprocessor_churn.joblib"))
    assert os.path.exists(os.path.join(base_dir, "churn_pfe.db"))

def test_base_donnees_clients():
    base_dir = "Projet Jira" if os.path.exists("Projet Jira/churn_pfe.db") else "."
    conn = sqlite3.connect(os.path.join(base_dir, "churn_pfe.db"))
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Clients")
    nb_clients = cursor.fetchone()[0]
    conn.close()
    assert nb_clients == 7043

def test_api_login_valide_et_invalide():
    res_ok = client.post("/login", json={"username": "mame_awa", "password": "miage2027"})
    assert res_ok.status_code == 200
    assert res_ok.json()["role"] == "Analyste"

    res_ko = client.post("/login", json={"username": "mame_awa", "password": "mauvais_mot_de_passe"})
    assert res_ko.status_code == 401

def test_api_prediction_churn():
    payload = {
        "gender": "Female", "SeniorCitizen": 0, "Partner": "No", "Dependents": "No",
        "tenure": 2, "PhoneService": "Yes", "MultipleLines": "No",
        "InternetService": "Fiber optic", "OnlineSecurity": "No", "OnlineBackup": "No",
        "DeviceProtection": "No", "TechSupport": "No", "StreamingTV": "No",
        "StreamingMovies": "No", "Contract": "Month-to-month", "PaperlessBilling": "Yes",
        "PaymentMethod": "Electronic check", "MonthlyCharges": 85.5, "TotalCharges": 171.0
    }
    res = client.post("/predict", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert 0 <= data["probabilite_churn_pct"] <= 100
    assert data["niveau_risque"] in ["Faible", "Modéré", "Élevé"]
