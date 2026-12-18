import json, joblib, pandas as pd
from contextlib import closing
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.database import connect
from src.preprocess import FEATURES, add_time_features
from src.risk_score import calculate_risk_score, get_risk_level

MODEL_PATH, VERSION = "models/fraud_model.joblib", "v1"
app = FastAPI(title="Payment Fraud Detection API")

class Transaction(BaseModel):
    transaction_id: str = Field(min_length=1)
    amount: float = Field(gt=0, allow_inf_nan=False)
    hour: int = Field(ge=0, le=23)
    is_new_device: int = Field(ge=0, le=1)
    transactions_last_hour: int = Field(ge=0)
    location_changed: int = Field(ge=0, le=1)
    previous_failed_attempts: int = Field(ge=0)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(t: Transaction):
    payload = json.dumps(t.model_dump(), sort_keys=True)
    with closing(connect()) as db, db:
        old = db.execute("SELECT * FROM transactions WHERE transaction_id=?", (t.transaction_id,)).fetchone()
        if old:
            if old["payload"] != payload:
                raise HTTPException(409, "transaction_id already used with different details")
            return {k: old[k] for k in ("transaction_id", "risk_score", "risk_level", "action")}
        try:
            model = joblib.load(MODEL_PATH)
        except Exception:
            raise HTTPException(503, "model unavailable")
        X = add_time_features(pd.DataFrame([t.model_dump()]))[FEATURES]
        score = calculate_risk_score(float(model.predict_proba(X)[0, 1]))
        level, action = get_risk_level(score)
        db.execute("INSERT INTO transactions(transaction_id,payload,amount,risk_score,risk_level,action,model_version) VALUES(?,?,?,?,?,?,?)",
                   (t.transaction_id, payload, t.amount, score, level, action, VERSION))
        if level == "HIGH":
            db.execute("INSERT INTO alerts(transaction_id,risk_score) VALUES(?,?)", (t.transaction_id, score))
    return dict(transaction_id=t.transaction_id, risk_score=score, risk_level=level, action=action)
