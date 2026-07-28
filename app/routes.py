from fastapi import APIRouter

from app.responses import success_response

from app.schemas import PatientData
from app.services import predict_disease

router = APIRouter()


@router.get("/")
def home():

    return {

        "message": "Welcome to AI Healthcare API 🚀",

        "status": "Running Successfully"

    }


@router.post("/predict")
def predict(patient: PatientData):

    result = predict_disease(patient.model_dump())

    return result

from src.prediction import DiseasePredictor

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

@router.get("/model-info")
def model_info():

    return {

        "project": "AI Healthcare App",

        "model": "RandomForestClassifier",

        "problem_type": "Multi Class Classification",

        "target_column": "disease",

        "version": "2.0"

    }

@router.post("/predict")
def predict(patient: PatientData):

    result = predict_disease(patient.model_dump())

    return success_response(result)

    