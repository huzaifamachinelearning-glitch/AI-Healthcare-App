from src.prediction import DiseasePredictor

predictor = DiseasePredictor()


def predict_disease(patient_data: dict):

    return predictor.predict(patient_data)