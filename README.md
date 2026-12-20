# 📊 Prédiction du Churn Client & Plateforme d'Aide à la Rétention

**Projet de Fin d'Études (PFE) — Licence 3 Analyse de Données & Développement Informatique**  
* **Étudiante :** Mame Awa Yombe DIOME  
* **Établissement :** MIAGE Casablanca (Année universitaire 2026/2027)  
* **Encadrant :** M. Mezui  

---

## 🎯 Contexte et Objectifs
La fidélisation client est un enjeu stratégique majeur dans le secteur des télécommunications, où le coût d'acquisition d'un nouveau client dépasse largement celui de sa rétention. Ce projet propose une solution complète de **Data Science & Génie Logiciel** permettant :
1. D'identifier les facteurs déterminants de résiliation (*Churn*) sur un portefeuille de **7 043 clients**.
2. De prédire la probabilité individuelle de départ grâce à un modèle de Machine Learning entraîné sur des données rééquilibrées (**SMOTE**).
3. D'offrir aux équipes métiers une **API REST sécurisée** et un **Tableau de Bord interactif** pour cibler les campagnes de rétention.

---

## 🛠️ Architecture & Stack Technique
* **Gestion de projet Agile :** Jira Software (Scrum sur 6 Sprints, traçabilité GitHub ↔ Jira)
* **Data Science & ML :** Python 3.11, Pandas, NumPy, Scikit-learn, XGBoost, Imbalanced-learn (SMOTE)
* **Base de données & Backend :** SQLite (`churn_pfe.db`), FastAPI, Uvicorn, Pydantic
* **Interface Utilisateur (Frontend) :** Streamlit, Matplotlib, Seaborn
* **Qualité & Déploiement :** Pytest (Tests unitaires), Docker

---

## 📂 Structure du Dépôt
* `Sprint1_EDA_Churn_Mame_Awa_DIOME.ipynb` : Audit, nettoyage et analyse exploratoire visuelle (EDA).
* `telco_churn_clean.csv` : Jeu de données nettoyé et prêt pour la modélisation.
* `Sprint2_ML_Churn_Mame_Awa_DIOME.ipynb` : Prétraitement, SMOTE, comparaison des algorithmes et évaluation ROC-AUC.
* `preprocessor_churn.joblib` & `best_model_churn.joblib` : Pipeline de transformation et modèle **Random Forest** retenu (**ROC-AUC = 0.84**).
* `database_setup.py` & `churn_pfe.db` : Modélisation SQL (tables `Utilisateurs`, `Clients`, `Predictions`) et chiffrement SHA-256.
* `api_churn.py` : API REST exposant `/login` (contrôle d'accès par rôle) et `/predict` (scoring en temps réel).
* `app_streamlit.py` : Application Web interactive (KPIs globaux, simulateur individuel et export CSV des clients à risque).
* `test_churn.py` : Suite de tests unitaires automatisés (`pytest`).
* `Dockerfile` & `requirements.txt` : Conteneurisation de l'application pour le déploiement.

---

## 🚀 Installation et Lancement Rapide

### 1. Installation des dépendances
```bash
pip install -r requirements.txt
```

### 2. Initialisation de la base de données
```bash
python database_setup.py
```

### 3. Lancement de l'API REST (Swagger UI)
```bash
uvicorn api_churn:app --reload
# Interface accessible sur : http://localhost:8000/docs
```

### 4. Lancement de l'Application Web Streamlit
```bash
streamlit run app_streamlit.py
# Interface accessible sur : http://localhost:8501
```

### 5. Exécution des tests unitaires
```bash
pytest -v test_churn.py
```
