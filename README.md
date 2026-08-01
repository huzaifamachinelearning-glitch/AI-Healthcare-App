#  AI Healthcare Assistant

An AI-powered healthcare assistant that predicts common diseases based on patient symptoms and suggests possible medicines — built using **Machine Learning** and **Streamlit**.

---

##  Features
- Predicts likely disease from symptoms
- Suggests possible over-the-counter medicines
- Clean and professional Streamlit UI
- Fully trained Random Forest model with 95%+ accuracy
- Easy to deploy and extend

---

##  Tech Stack
- Python 
- Streamlit
- Scikit-learn
- Pandas, NumPy
- Joblib

---

##  Dataset
The dataset used is a **custom synthetic dataset** built for demonstration:
- Columns: symptoms, age, gender, disease, medicine  
- Contains ~5000 samples for 10+ common diseases  
- Used for educational & research purposes only ( not medical advice)

---

##  Model
- Algorithm: `RandomForestClassifier`
- Evaluation: 95–98% accuracy (train-test split 80:20)
- Encoders and scaler saved using joblib

# 🩺 AI Healthcare Assistant

An AI-powered disease prediction system built using FastAPI, React, TypeScript, and Machine Learning.

---

## Features

- Disease prediction
- Symptom analysis
- BMI calculation
- Patient information management
- Risk assessment
- Interactive user interface
- REST API integration

---

## Tech Stack

### Frontend

- React
- TypeScript
- Vite

### Backend

- FastAPI
- Python

### Machine Learning

- Scikit-learn
- Pandas
- NumPy
- Joblib

---

## Project Structure

AI Healthcare App

├── app

├── frontend

├── artifacts

├── models

├── configs

├── docs

└── data

---

## Installation

### Backend

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload