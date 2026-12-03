import joblib
import numpy as np
from fastapi import FastAPI,HTTPException
from pathlib import Path
from fastapi.responses import FileResponse
from pydantic import BaseModel,Field
import uvicorn


app = FastAPI(title="custometr_churn_api",description= "api serviece provided by fast api",
              version="1.0.0")


BASE_DIR = Path(__file__).resolve().parent

try:
    model = joblib.load("churn_model.pkl")
except Exception:
    model = None

class CustomerInput(BaseModel):
    tenure : int = Field(...,le=120,ge=1,description='months with company',example=12)
    monthly_charges :float = Field(...,gt =0,description="monthly bill amount",example=85.5)
    total_charges:float = Field(...,gt=0,description="total billl amount",example=1026.00)

class CustomerOutput(BaseModel):
    churn_prediction :int 
    churn_probability :float
    risk_level:str

@app.get("/")
def home():
    return {"message":"welcome tO customer churn prediction api"}


@app.get("/ui")
def serve_ui():
    return FileResponse(BASE_DIR / "home.html")

@app.get("/health")
def health_check():
    if model is None:
        raise HTTPException(status_code=500,detail="model is missing")
    return {"status":"healthy","model_loaded":True}

@app.post("/predict",response_model=CustomerOutput)
def predict_churn(data:CustomerInput):
    if model is None:
        raise HTTPException(status_code=500,detail="model is missing")
    features = np.array([[data.tenure,data.monthly_charges,data.total_charges]])
    pred_class = int(model.predict(features)[0])
    pred_prob = float(model.predict_proba(features)[0][1])
    risk = "high risk" if pred_class==1 else "low risk"

    return CustomerOutput(churn_prediction =pred_class,churn_probability=pred_prob,risk_level=risk)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080)