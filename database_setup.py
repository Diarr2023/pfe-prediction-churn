import sqlite3
import hashlib
import pandas as pd

conn = sqlite3.connect("churn_pfe.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Utilisateurs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('Admin', 'Analyste'))
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    gender TEXT, SeniorCitizen INTEGER, Partner TEXT, Dependents TEXT,
    tenure INTEGER, PhoneService TEXT, MultipleLines TEXT, InternetService TEXT,
    OnlineSecurity TEXT, OnlineBackup TEXT, DeviceProtection TEXT, TechSupport TEXT,
    StreamingTV TEXT, StreamingMovies TEXT, Contract TEXT, PaperlessBilling TEXT,
    PaymentMethod TEXT, MonthlyCharges REAL, TotalCharges REAL, Churn INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date_prediction TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tenure INTEGER, Contract TEXT, MonthlyCharges REAL,
    probabilite_churn REAL, niveau_risque TEXT
)
""")

def hash_pwd(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()

cursor.executemany(
    "INSERT OR IGNORE INTO Utilisateurs (username, password_hash, role) VALUES (?, ?, ?)",
    [("admin", hash_pwd("admin123"), "Admin"), ("mame_awa", hash_pwd("miage2027"), "Analyste")]
)

cursor.execute("SELECT COUNT(*) FROM Clients")
if cursor.fetchone()[0] == 0:
    df = pd.read_csv("telco_churn_clean.csv")
    df.to_sql("Clients", conn, if_exists="append", index=False)

conn.commit()
conn.close()
