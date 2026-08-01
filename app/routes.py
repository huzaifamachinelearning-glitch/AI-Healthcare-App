"""
====================================================
FastAPI Routes
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""

from fastapi import APIRouter

from app.schemas import PatientData
from app.responses import success_response
from app.services import predict_disease

from src.prediction import DiseasePredictor


router = APIRouter()


# ==================================================
# HOME
# ==================================================

@router.get("/")
def home():

    return {
        "message": "Welcome to AI Healthcare API 🚀",
        "status": "Running Successfully"
    }


# ==================================================
# PREDICTION
# ==================================================

@router.post("/predict")
def predict(patient: PatientData):

    result = predict_disease(
        patient.model_dump()
    )

    return result


# ==================================================
# HEALTH CHECK
# ==================================================

@router.get("/health")
def health():

    try:

        DiseasePredictor()

        return {
            "status": "healthy",
            "model_loaded": True,
            "api": "running"
        }

    except Exception as e:

        return {
            "status": "unhealthy",
            "model_loaded": False,
            "error": str(e)
        }


# ==================================================
# MODEL INFORMATION
# ==================================================

@router.get("/model-info")
def model_info():

    return {
        "project": "AI Healthcare App",
        "model": "RandomForestClassifier",
        "problem_type": "Multi Class Classification",
        "target_column": "disease",
        "version": "2.0"
    }


# # app/routes.py
# from fastapi import APIRouter, HTTPException
# from pydantic import BaseModel
# from typing import Optional, Dict, Any

# router = APIRouter()

# # Define request model
# class PatientData(BaseModel):
#     age: int
#     gender: str
#     height_cm: float
#     weight_kg: float
#     bmi: Optional[float] = None
#     smoking: str
#     alcohol: str
#     family_history: str
#     temperature: float
#     heart_rate: int
#     blood_pressure: str
#     oxygen_level: float
#     fever: int
#     cough: int
#     fatigue: int
#     headache: int
#     body_pain: int
#     sore_throat: int
#     runny_nose: int
#     shortness_of_breath: int
#     chest_pain: int
#     nausea: int
#     vomiting: int
#     diarrhea: int
#     abdominal_pain: int
#     chills: int
#     sweating: int
#     skin_rash: int
#     loss_of_appetite: int
#     dizziness: int
#     severity: str
#     hospitalization: str

# # Define response model
# class PredictionResponse(BaseModel):
#     predicted_disease: str
#     confidence: float

# @router.post("/predict", response_model=PredictionResponse)
# async def predict_disease(patient_data: PatientData):
#     """
#     Predict disease based on patient data
#     """
#     try:
#         # Your ML prediction logic here
#         # This is just a placeholder
#         result = {
#             "predicted_disease": "Sample Disease",
#             "confidence": 0.85
#         }
#         return result
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

# @router.get("/test")
# async def test_endpoint():
#     """
#     Test endpoint to verify router is working
#     """
#     return {"message": "Router is working!"}