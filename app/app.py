# # # app.py

# # import streamlit as st
# # import joblib
# # import numpy as np
# # import pandas as pd
# # from PIL import Image

# # # ----------------------------
# # # Load all saved models & encoders
# # # ----------------------------
# # model = joblib.load("final_rf_model.pkl")
# # scaler = joblib.load("scaler.pkl")
# # le_gender = joblib.load("le_gender.pkl")
# # le_disease = joblib.load("le_disease.pkl")
# # le_medicine = joblib.load("le_medicine.pkl")

# # # ----------------------------
# # # Streamlit Page Config
# # # ----------------------------
# # st.set_page_config(page_title="Smart Health Assistant", page_icon="💊", layout="wide")

# # # ----------------------------
# # # Header Section
# # # ----------------------------
# # st.title("💊 Smart Health Assistant")
# # st.markdown("""
# # Welcome to **Smart Health Assistant**, an AI-powered app that helps you find the **most suitable medicine** 
# # for common health problems based on your basic details and disease type.
# # """)

# # st.markdown("---")

# # # ----------------------------
# # # Display Disease Images Section
# # # ----------------------------
# # st.subheader("🩺 This app is designed for these common diseases:")

# # cols = st.columns(5)

# # with cols[0]:
# #     st.image("https://cdn-icons-png.flaticon.com/512/3209/3209265.png", caption="Cough (खांसी)", use_container_width=True)
# # with cols[1]:
# #     st.image("https://cdn-icons-png.flaticon.com/512/3209/3209263.png", caption="Fever (बुखार)", use_container_width=True)
# # with cols[2]:
# #     st.image("https://cdn-icons-png.flaticon.com/512/4661/4661440.png", caption="Vomiting (उल्टी)", use_container_width=True)
# # with cols[3]:
# #     st.image("https://cdn-icons-png.flaticon.com/512/4371/4371235.png", caption="Headache (सिरदर्द)", use_container_width=True)
# # with cols[4]:
# #     st.image("https://cdn-icons-png.flaticon.com/512/4359/4359962.png", caption="Stomach Pain (पेट दर्द)", use_container_width=True)

# # st.markdown("---")


# # # ----------------------------
# # # Input Section
# # # ----------------------------
# # st.subheader("🧍‍♂️ Patient Details")

# # col1, col2 = st.columns(2)

# # with col1:
# #     gender = st.selectbox("Select Gender", le_gender.classes_)
# #     age = st.number_input("Enter Age", min_value=1, max_value=120, value=25)

# # with col2:
# #     disease = st.selectbox("Select Disease", le_disease.classes_)

# # st.markdown("---")

# # # ----------------------------
# # # Prediction Button
# # # ----------------------------
# # if st.button("🔍 Predict Medicine"):
# #     try:
# #         # Encode inputs
# #         gender_encoded = le_gender.transform([gender])[0]
# #         disease_encoded = le_disease.transform([disease])[0]

# #         # Scale age
# #         input_scaled = scaler.transform([[gender_encoded, age, disease_encoded]])

# #         # Predict
# #         prediction = model.predict(input_scaled)
# #         medicine = le_medicine.inverse_transform(prediction)[0]

# #         # Display Result
# #         st.success(f"💊 Recommended Medicine for **{disease}**: **{medicine}**")

# #         st.balloons()
# #     except Exception as e:
# #         st.error(f"⚠️ Something went wrong: {e}")

# # # ----------------------------
# # # Footer
# # # ----------------------------
# # st.markdown("""
# # ---
# # 🌿 **Disclaimer:** This app is for educational purposes only. 
# # Consult a licensed doctor before taking any medication.
# # """)


# # app.py (Corrected & Robust Streamlit App)
# import streamlit as st
# import joblib
# import numpy as np
# import pandas as pd
# import os

# # ----------------------------
# # Helper: safe image loader (fallback to URL)
# # ----------------------------
# def safe_image(path, fallback_url):
#     if path and os.path.exists(path):
#         return path
#     return fallback_url

# # ----------------------------
# # Load artifacts (model + preprocessors + encoders)
# # ----------------------------
# MODEL_PATH = "final_rf_model.pkl"
# SCALER_PATH = "scaler.pkl"
# LE_GENDER_PATH = "le_gender.pkl"
# LE_DISEASE_PATH = "le_disease.pkl"
# # (We will map disease -> medicine via dictionary below)

# model = joblib.load(MODEL_PATH)
# scaler = joblib.load(SCALER_PATH)
# le_gender = joblib.load(LE_GENDER_PATH)
# le_disease = joblib.load(LE_DISEASE_PATH)

# # ----------------------------
# # IMPORTANT: define the exact feature order used in training
# # This must match training X.columns order: [symptom1, symptom2, ..., age, gender]
# # ----------------------------
# FEATURE_SYMPTOMS = [
#     "fever","cough","sore_throat","runny_nose","headache",
#     "nausea","vomiting","fatigue","body_pain","stomach_pain",
#     "chills","sweating","skin_rash","thirst","frequent_urination",
#     "shortness_of_breath","pale_skin","bloating"
# ]
# # final feature order used for scaler: symptoms + ['age','gender_encoded']
# FEATURE_ORDER = FEATURE_SYMPTOMS + ["age","gender"]

# # ----------------------------
# # disease -> medicine mapping (must be same as training)
# # Keep this consistent with your training data's medicines dict
# # ----------------------------
# DISEASE_MEDICINE_MAP = {
#     "common_cold":"Cetirizine, Paracetamol",
#     "flu":"Tamiflu, Paracetamol",
#     "migraine":"Sumatriptan, Naproxen",
#     "food_poisoning":"ORS, Metronidazole",
#     "allergy":"Cetirizine, Levocetirizine",
#     "acidity":"Pantoprazole, Antacid",
#     "typhoid":"Ciprofloxacin, Paracetamol",
#     "malaria":"Artemether, Lumefantrine",
#     "diabetes":"Metformin, Glibenclamide",
#     "anemia":"Iron supplements, Folic acid"
# }

# # ----------------------------
# # Streamlit page config
# # ----------------------------
# st.set_page_config(page_title="Smart Health Assistant", page_icon="💊", layout="wide")
# st.title("💊 Smart Health Assistant")
# st.markdown("AI-powered early suggestion tool — select symptoms and get a medicine suggestion (educational only).")

# st.markdown("---")

# # ----------------------------
# # Disease images area (safe loading)
# # ----------------------------
# st.subheader("🩺 Covered conditions (examples)")
# cols = st.columns(5)
# # fallback URLs (icons)
# fallbacks = [
#     "https://cdn-icons-png.flaticon.com/512/3209/3209265.png",
#     "https://cdn-icons-png.flaticon.com/512/3209/3209263.png",
#     "https://cdn-icons-png.flaticon.com/512/4661/4661440.png",
#     "https://cdn-icons-png.flaticon.com/512/4371/4371235.png",
#     "https://cdn-icons-png.flaticon.com/512/4359/4359962.png"
# ]
# local_imgs = [
#     "images/cough.jpg", "images/fever.jpg", "images/vomiting.jpg",
#     "images/headache.jpg", "images/stomach_pain.jpg"
# ]
# captions = ["Cough (खांसी)","Fever (बुखार)","Vomiting (उल्टी)","Headache (सिरदर्द)","Stomach Pain (पेट दर्द)"]

# for i, c in enumerate(cols):
#     img_path = safe_image(local_imgs[i], fallbacks[i])
#     with c:
#         st.image(img_path, caption=captions[i], use_container_width=True)

# st.markdown("---")

# # ----------------------------
# # Input: demographics
# # ----------------------------
# st.sidebar.header("Patient Details")
# name = st.sidebar.text_input("Name (optional)")
# age = st.sidebar.number_input("Age", min_value=1, max_value=120, value=25)
# gender = st.sidebar.selectbox("Gender", le_gender.classes_)

# st.sidebar.markdown("---")
# st.sidebar.markdown("Select all symptoms you have:")

# # ----------------------------
# # ----------------------------
# # Input: symptoms (checkboxes)
# # ----------------------------
# st.sidebar.markdown("### 🩺 Select Symptoms")
# selected = []

# # Create two columns inside the sidebar for better layout
# col1, col2 = st.sidebar.columns(2)

# for i, symptom in enumerate(FEATURE_SYMPTOMS):
#     label = symptom.replace("_", " ").title()
#     # Alternate between the two columns
#     if i % 2 == 0:
#         if col1.checkbox(label):
#             selected.append(symptom)
#     else:
#         if col2.checkbox(label):
#             selected.append(symptom)

# st.sidebar.markdown("---")
# predict_btn = st.sidebar.button("🔍 Predict")


# # ----------------------------
# # Predict logic: build full feature vector matching training
# # ----------------------------
# # if predict_btn:
# #     try:
# #         # 1) build feature vector in correct order
# #         feature_values = []
# #         for s in FEATURE_SYMPTOMS:
# #             feature_values.append(1 if s in selected else 0)

# #         # 2) append age and gender_encoded in the same order used in training
# #         feature_values.append(age)
# #         gender_encoded = int(le_gender.transform([gender])[0])
# #         feature_values.append(gender_encoded)

# #         X_input = np.array(feature_values).reshape(1, -1)  # shape (1, n_features)

# #         # 3) Scale (scaler was fit on same shape)
# #         X_scaled = scaler.transform(X_input)

# #         # 4) predict
# #         pred_encoded = model.predict(X_scaled)[0]
# #         pred_proba = np.max(model.predict_proba(X_scaled)) * 100

# #         # 5) decode disease name
# #         disease_name = le_disease.inverse_transform([pred_encoded])[0]
# #         medicine_suggestion = DISEASE_MEDICINE_MAP.get(disease_name, "No suggestion available")

# #         # 6) Display nicely
# #         st.markdown("## 🩺 Prediction Result")
# #         st.success(f"**Predicted condition:** {disease_name.replace('_',' ').title()}")
# #         st.info(f"**Suggested medicine(s):** {medicine_suggestion}")
# #         st.metric(label="Model Confidence", value=f"{pred_proba:.2f}%")

# #         st.markdown("### 🔎 Notes")
# #         st.write("- This is an AI-based early suggestion tool. Always consult a licensed physician before taking medicines.")
# #         if name:
# #             st.write(f"**Patient:** {name}, Age: {age}, Gender: {gender}")

# #     except Exception as e:
# #         st.error(f"⚠️ Error during prediction: {e}")
# #         st.exception(e)

# # else:
# #     st.info("Select symptoms and click Predict in the sidebar.")

# if predict_btn:
#     try:
#         # ----------------------------
#         # 1) Build feature vector in correct order
#         # ----------------------------
#         feature_values = []
#         for s in FEATURE_SYMPTOMS:
#             feature_values.append(1 if s in selected else 0)

#         # ----------------------------
#         # 2) Include disease, age, gender (must match training order)
#         # ----------------------------
#         disease = st.sidebar.selectbox("Select your diagnosed / suspected disease", le_disease.classes_)
#         disease_encoded = int(le_disease.transform([disease])[0])
#         feature_values.append(disease_encoded)   # disease feature
#         feature_values.append(age)               # age feature
#         gender_encoded = int(le_gender.transform([gender])[0])
#         feature_values.append(gender_encoded)    # gender feature

#         # Convert to numpy array and reshape
#         X_input = np.array(feature_values).reshape(1, -1)  # shape (1, 21)

#         # ----------------------------
#         # 3) Scale features
#         # ----------------------------
#         X_scaled = scaler.transform(X_input)

#         # ----------------------------
#         # 4) Predict
#         # ----------------------------
#         pred_encoded = model.predict(X_scaled)[0]
#         pred_proba = np.max(model.predict_proba(X_scaled)) * 100

#         # Decode disease name and get medicine
#         disease_name = le_disease.inverse_transform([pred_encoded])[0]
#         medicine_suggestion = DISEASE_MEDICINE_MAP.get(disease_name, "No suggestion available")

#         # ----------------------------
#         # 5) Display nicely
#         # ----------------------------
#         st.markdown("## 🩺 Prediction Result")
#         st.success(f"**Predicted condition:** {disease_name.replace('_',' ').title()}")
#         st.info(f"**Suggested medicine(s):** {medicine_suggestion}")
#         st.metric(label="Model Confidence", value=f"{pred_proba:.2f}%")

#         st.markdown("### 🔎 Notes")
#         st.write("- This is an AI-based early suggestion tool. Always consult a licensed physician before taking medicines.")
#         if name:
#             st.write(f"**Patient:** {name}, Age: {age}, Gender: {gender}")

#     except Exception as e:
#         st.error(f"⚠️ Error during prediction: {e}")
#         st.exception(e)

# else:
#     st.info("Select symptoms, disease, age and gender, then click Predict.")


# st.markdown("---")
# st.caption("Developed for educational/demo purposes. Not a medical device.")
