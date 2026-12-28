from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from risk_engine import predict_risk
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


class Patient(BaseModel):
    Age: int
    Gender: str
    Symptoms: str
    Blood_Pressure: int
    Heart_Rate: int
    Temperature: float
    SpO2: int
    BMI: float
    Allergies: str
    Current_Medication: str
    Pre_Existing_Conditions: str

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/predict")
def predict(patient: Patient):
    try:
        data = patient.dict()
        result = predict_risk(data)
        return result

    except Exception:
        raise HTTPException(status_code=500, detail="Prediction unavailable.") from None
