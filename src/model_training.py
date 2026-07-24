"""
====================================================
Model Training Module
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""

import sys

from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from configs.config import (
    PIPELINE_PATH,
    TARGET_ENCODER_PATH,
    RANDOM_STATE
)

from src.utils import (
    logger,
    CustomException,
    save_object
)


class ModelTrainer:

    def __init__(
        self,
        X_train,
        X_test,
        y_train,
        y_test,
        preprocessor,
        target_encoder
    ):

        self.X_train = X_train
        self.X_test = X_test
        self.y_train = y_train
        self.y_test = y_test
        self.preprocessor = preprocessor
        self.target_encoder = target_encoder

    # ====================================================
    # Train Model
    # ====================================================

    def train_model(self):

        try:

            logger.info("=" * 60)
            logger.info("Starting Model Training...")
            logger.info("=" * 60)

            # ----------------------------------------
            # Random Forest Model
            # ----------------------------------------

            model = RandomForestClassifier(

                n_estimators=200,

                random_state=RANDOM_STATE

            )

            # ----------------------------------------
            # Complete ML Pipeline
            # ----------------------------------------

            pipeline = Pipeline(

                steps=[

                    ("preprocessor", self.preprocessor),

                    ("classifier", model)

                ]

            )

            # ----------------------------------------
            # Train Pipeline
            # ----------------------------------------

            pipeline.fit(

                self.X_train,

                self.y_train

            )

            logger.info("Model Trained Successfully")

            # ----------------------------------------
            # Prediction
            # ----------------------------------------

            y_pred = pipeline.predict(

                self.X_test

            )

            accuracy = accuracy_score(

                self.y_test,

                y_pred

            )

            logger.info(f"Accuracy : {accuracy:.4f}")

            # ----------------------------------------
            # Save Pipeline
            # ----------------------------------------

            save_object(

                PIPELINE_PATH,

                pipeline

            )

            save_object(

                TARGET_ENCODER_PATH,

                self.target_encoder

            )

            logger.info("Pipeline Saved Successfully")

            logger.info("=" * 60)

            return accuracy

        except Exception as e:

            raise CustomException(e, sys)


# ====================================================
# Testing
# ====================================================

if __name__ == "__main__":

    from src.data_ingestion import DataIngestion
    from src.data_validation import DataValidation
    from src.data_transformation import DataTransformation

    ingestion = DataIngestion()

    df = ingestion.load_data()

    validator = DataValidation(df)

    validator.validate()

    transformer = DataTransformation(df)

    (
        X_train,
        X_test,
        y_train,
        y_test,
        preprocessor,
        target_encoder
    ) = transformer.initiate_transformation()

    trainer = ModelTrainer(

        X_train,

        X_test,

        y_train,

        y_test,

        preprocessor,

        target_encoder

    )

    accuracy = trainer.train_model()

    print(f"\nFinal Accuracy : {accuracy:.4f}")