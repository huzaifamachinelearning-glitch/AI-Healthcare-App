"""
====================================================
FastAPI Services
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""

from src.prediction import DiseasePredictor
from app.recommendations import recommendations


# Create predictor once when the API starts
predictor = DiseasePredictor()


def predict_disease(patient_data: dict):

    result = predictor.predict(patient_data)

    confidence = result["confidence"]

    if confidence >= 80:
        risk = "High"
    elif confidence >= 60:
        risk = "Medium"
    else:
        risk = "Low"

    result["risk_level"] = risk
    result["recommendation"] = recommendations.get(
        result["predicted_disease"],
        "Please consult a healthcare professional."
)

    return result

