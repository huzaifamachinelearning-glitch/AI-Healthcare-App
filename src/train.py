"""
=========================================
Model Training Pipeline
=========================================
"""

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

from config import *

# -----------------------------------------
# Load Dataset
# -----------------------------------------

df = pd.read_csv(DATA_PATH)

print(df.shape)

# -----------------------------------------
# Split Features and Target
# -----------------------------------------

X = df.drop(TARGET_COLUMN, axis=1)

y = df[TARGET_COLUMN]

# Encode Target

target_encoder = LabelEncoder()

y = target_encoder.fit_transform(y)

# -----------------------------------------
# Identify Columns
# -----------------------------------------

categorical_features = X.select_dtypes(include=["object"]).columns.tolist()

numerical_features = X.select_dtypes(include=["int64","float64"]).columns.tolist()

print("\nCategorical :", categorical_features)

print("\nNumerical :", numerical_features)

# -----------------------------------------
# Preprocessing
# -----------------------------------------

preprocessor = ColumnTransformer(

    transformers=[

        (

            "num",

            StandardScaler(),

            numerical_features

        ),

        (

            "cat",

            OneHotEncoder(handle_unknown="ignore"),

            categorical_features

        )

    ]

)

# -----------------------------------------
# Complete Pipeline
# -----------------------------------------

pipeline = Pipeline(

    steps=[

        ("preprocessor", preprocessor),

        (

            "classifier",

            RandomForestClassifier(

                random_state=RANDOM_STATE

            )

        )

    ]

)

# -----------------------------------------
# Train Test Split
# -----------------------------------------

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=TEST_SIZE,

    random_state=RANDOM_STATE,

    stratify=y

)

# -----------------------------------------
# Train
# -----------------------------------------

print("\nTraining Model...")

pipeline.fit(

    X_train,

    y_train

)

# -----------------------------------------
# Prediction
# -----------------------------------------

predictions = pipeline.predict(

    X_test

)

accuracy = accuracy_score(

    y_test,

    predictions

)

print("\nAccuracy :", accuracy)

print(

    classification_report(

        y_test,

        predictions

    )

)

# -----------------------------------------
# Save Pipeline
# -----------------------------------------

joblib.dump(

    pipeline,

    PIPELINE_PATH

)

joblib.dump(

    target_encoder,

    "models/target_encoder.pkl"

)

print("\nPipeline Saved Successfully")