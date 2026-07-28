from pydantic import BaseModel

class PatientData(BaseModel):

    age: int
    gender: str

    height_cm: float
    weight_kg: float
    bmi: float

    smoking: str
    alcohol: str
    family_history: str

    temperature: float
    heart_rate: int
    blood_pressure: str
    oxygen_level: int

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