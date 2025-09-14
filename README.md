
# Buyer Screening System - Advanced (ML + SHAP + Audit Logs)

## Quick start (Windows PowerShell)

1. Open terminal in this folder:
```powershell
cd buyer_screening_system_advanced
python -m venv venv
.\venv\Scripts\Activate
```

2. Install backend deps:
```powershell
pip install -r backend/requirements.txt
```

3. Train model (optional - first time):
```powershell
cd backend
python -c "from backend.model import train_and_save; print(train_and_save(3000))"
```

4. Run backend:
```powershell
cd backend
uvicorn main:app --reload --port 8000
```

5. Run frontend (new terminal):
```powershell
cd frontend
streamlit run app.py
```

## Features added
- XGBoost model trained on synthetic data for high-risk classification
- SHAP explainer saved and served to show feature contributions
- Rule-based reason codes from sanctions.json merged with ML output
- SQLite audit log of each scoring event (backend/audit.db)
- Rescore simulation endpoint to demo continuous monitoring
- Streamlit dashboard showing SHAP contributions and allowing rescore simulation
