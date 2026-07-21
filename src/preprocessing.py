"""
=============================================
Healthcare Data Preprocessing Pipeline
Author : Mohammad Huzaifa Ansari
Project : AI Healthcare App
=============================================
"""

import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler


class HealthcarePreprocessor:

    def __init__(self, data_path):

        self.data_path = data_path

        self.data = None

        self.label_encoders = {}

        self.scaler = StandardScaler()

    # -----------------------------------------
    # Load Dataset
    # -----------------------------------------

    def load_data(self):

        print("Loading dataset...")

        self.data = pd.read_csv(self.data_path)

        print("Dataset Loaded Successfully")
        print(self.data.shape)

        return self.data

    # -----------------------------------------
    # Validate Dataset
    # -----------------------------------------

    def validate_dataset(self):

        print("\nValidating Dataset...")

        print("Missing Values")
        print(self.data.isnull().sum())

        print("\nDuplicate Rows :", self.data.duplicated().sum())

    # -----------------------------------------
    # Encode Categorical Columns
    # -----------------------------------------

    def encode_features(self):

        categorical_columns = self.data.select_dtypes(include="object").columns

        for column in categorical_columns:

            encoder = LabelEncoder()

            self.data[column] = encoder.fit_transform(self.data[column])

            self.label_encoders[column] = encoder

        print("\nEncoding Completed")

    # -----------------------------------------
    # Split X and y
    # -----------------------------------------

    def split_features_target(self):

        X = self.data.drop("disease", axis=1)

        y = self.data["disease"]

        return X, y

    # -----------------------------------------
    # Train Test Split
    # -----------------------------------------

    def split_dataset(self, X, y):

        X_train, X_test, y_train, y_test = train_test_split(

            X,
            y,

            test_size=0.2,

            random_state=42,

            stratify=y

        )

        return X_train, X_test, y_train, y_test

    # -----------------------------------------
    # Feature Scaling
    # -----------------------------------------

    def scale_data(self, X_train, X_test):

        numerical_columns = X_train.select_dtypes(include=["int64", "float64"]).columns

        X_train[numerical_columns] = self.scaler.fit_transform(
            X_train[numerical_columns]
        )

        X_test[numerical_columns] = self.scaler.transform(
            X_test[numerical_columns]
        )

        return X_train, X_test

    # -----------------------------------------
    # Save Artifacts
    # -----------------------------------------

    def save_artifacts(self):

        os.makedirs("models", exist_ok=True)

        joblib.dump(

            self.scaler,

            "models/scaler.pkl"

        )

        joblib.dump(

            self.label_encoders,

            "models/label_encoders.pkl"

        )

        print("\nArtifacts Saved Successfully")

    # -----------------------------------------
    # Complete Pipeline
    # -----------------------------------------

    def run_pipeline(self):

        self.load_data()

        self.validate_dataset()

        self.encode_features()

        X, y = self.split_features_target()

        X_train, X_test, y_train, y_test = self.split_dataset(X, y)

        X_train, X_test = self.scale_data(

            X_train,

            X_test

        )

        self.save_artifacts()

        print("\nPreprocessing Completed Successfully")

        return X_train, X_test, y_train, y_test


# ======================================================
# Main
# ======================================================

if __name__ == "__main__":

    preprocessor = HealthcarePreprocessor(

        "data/raw/healthcare_dataset_v2.csv"

    )

    X_train, X_test, y_train, y_test = preprocessor.run_pipeline()

    print("\nTrain Shape :", X_train.shape)

    print("Test Shape :", X_test.shape)