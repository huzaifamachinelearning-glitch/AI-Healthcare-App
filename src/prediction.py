"""
====================================================
Prediction Module
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""

import sys
import pandas as pd

from configs.config import (
    PIPELINE_PATH,
    TARGET_ENCODER_PATH
)

from src.utils import (
    load_object,
    logger,
    CustomException
)


class DiseasePredictor:

    def __init__(self):

        self.pipeline = load_object(PIPELINE_PATH)

        self.encoder = load_object(TARGET_ENCODER_PATH)

    # ----------------------------------------------

    def predict(self, input_data: dict):

        try:

            logger.info("Starting Prediction...")

            # Convert Dictionary to DataFrame
            input_df = pd.DataFrame([input_data])

            # Prediction
            prediction = self.pipeline.predict(input_df)

            # Probability
            probability = self.pipeline.predict_proba(input_df)

            confidence = probability.max() * 100

            # Decode Disease
            disease = self.encoder.inverse_transform(prediction)[0]

            logger.info("Prediction Completed")

            return {

                "predicted_disease": disease,

                "confidence": round(confidence, 2)

            }

        except Exception as e:

            raise CustomException(e, sys)

# ====================================================
# Testing
# ====================================================

if __name__ == "__main__":

    predictor = DiseasePredictor()

    sample = {
        "age": 30,
        "gender": "Male",
        "height_cm": 170.0,
        "weight_kg": 70.0,
        "bmi": 24.2,
        "smoking": "No",
        "alcohol": "No",
        "family_history": "Yes",
        "temperature": 101.5,
        "heart_rate": 95,
        "blood_pressure": "Normal",
        "oxygen_level": 97,
        "fever": 1,
        "cough": 1,
        "fatigue": 1,
        "headache": 1,
        "body_pain": 1,
        "sore_throat": 1,
        "runny_nose": 1,
        "shortness_of_breath": 0,
        "chest_pain": 0,
        "nausea": 0,
        "vomiting": 0,
        "diarrhea": 0,
        "abdominal_pain": 0,
        "chills": 1,
        "sweating": 0,
        "skin_rash": 0,
        "loss_of_appetite": 1,
        "dizziness": 0,
        "severity": "Medium",
        "hospitalization": "No"
    }

    result = predictor.predict(sample)

    print("\nPrediction Result")
    print(result)