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

---

##  How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/AI-Healthcare-App.git
   cd AI-Healthcare-App

##  Demo Screenshots

###  Disease Prediction Result
![App Screenshot 1](Images/Input Image.png.png)

###  Medicine Suggestion Output
![App Screenshot 2](Images/Output Image.png.png)