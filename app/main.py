# """
# ====================================================
# FastAPI Main Application
# AI Healthcare App
# Author : Mohammad Huzaifa Ansari
# ====================================================
# """
# from app.exceptions import custom_exception_handler
# from fastapi import FastAPI
# from app.routes import router
# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI(
#     title="AI Healthcare Disease Prediction API",
#     description="Predict diseases using Machine Learning",
#     version="1.0.0"
# )

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# app.add_exception_handler(
#     Exception,
#     custom_exception_handler
# )

# app.include_router(router)

# @app.get("/")

# def home():
#     return {
#         "message": "Welcome to AI Healthcare API 🚀",
#         "status": "Running Successfully"
#     }



from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()

# CORS - Allow all for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PatientData(BaseModel):
    age: int
    gender: str
    height_cm: float
    weight_kg: float
    bmi: Optional[float] = None
    smoking: str
    alcohol: str
    family_history: str
    temperature: float
    heart_rate: int
    blood_pressure: str
    oxygen_level: float
    fever: int
    cough: int
    fatigue: int
    headache: int
    body_pain: int
    sore_throat: int
    runny_nose: int
    shortness_of_breath: int
    chest_pain: int
    nausea: int
    vomiting: int
    diarrhea: int
    abdominal_pain: int
    chills: int
    sweating: int
    skin_rash: int
    loss_of_appetite: int
    dizziness: int
    severity: str
    hospitalization: str

@app.post("/predict")
async def predict(data: PatientData):
    # Simple prediction logic for testing
    symptoms_count = sum([
        data.fever, data.cough, data.fatigue, data.headache,
        data.body_pain, data.sore_throat, data.runny_nose,
        data.shortness_of_breath, data.chest_pain, data.nausea,
        data.vomiting, data.diarrhea, data.abdominal_pain,
        data.chills, data.sweating, data.skin_rash,
        data.loss_of_appetite, data.dizziness
    ])
    
    if symptoms_count >= 5:
        disease = "Severe Infection"
        confidence = 0.85
    elif symptoms_count >= 3:
        disease = "Moderate Infection"
        confidence = 0.70
    else:
        disease = "Mild Condition"
        confidence = 0.60
    
    return {
        "predicted_disease": disease,
        "confidence": confidence
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/")
async def root():
    return {"message": "API is running"}







