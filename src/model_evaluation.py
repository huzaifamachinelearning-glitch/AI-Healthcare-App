"""
====================================================
Model Evaluation Module
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""

import sys
import json
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from configs.config import REPORTS_DIR
from src.utils import logger, CustomException


class ModelEvaluation:

    def __init__(self, pipeline, X_test, y_test):

        self.pipeline = pipeline
        self.X_test = X_test
        self.y_test = y_test

    # ====================================================
    # Evaluate Model
    # ====================================================

    def evaluate(self):

        try:

            logger.info("=" * 60)
            logger.info("Starting Model Evaluation...")
            logger.info("=" * 60)

            # Prediction
            y_pred = self.pipeline.predict(self.X_test)

            # Metrics
            accuracy = accuracy_score(self.y_test, y_pred)

            precision = precision_score(
                self.y_test,
                y_pred,
                average="weighted"
            )

            recall = recall_score(
                self.y_test,
                y_pred,
                average="weighted"
            )

            f1 = f1_score(
                self.y_test,
                y_pred,
                average="weighted"
            )

            logger.info(f"Accuracy : {accuracy:.4f}")
            logger.info(f"Precision : {precision:.4f}")
            logger.info(f"Recall : {recall:.4f}")
            logger.info(f"F1 Score : {f1:.4f}")

            # =====================================
            # Classification Report
            # =====================================

            report = classification_report(
                self.y_test,
                y_pred
            )

            report_path = REPORTS_DIR / "classification_report.txt"

            with open(report_path, "w") as file:

                file.write(report)

            logger.info("Classification Report Saved")

            # =====================================
            # Metrics JSON
            # =====================================

            metrics = {

                "accuracy": float(accuracy),
                "precision": float(precision),
                "recall": float(recall),
                "f1_score": float(f1)

            }

            metrics_path = REPORTS_DIR / "metrics.json"

            with open(metrics_path, "w") as file:

                json.dump(metrics, file, indent=4)

            logger.info("Metrics Saved")

            # =====================================
            # Confusion Matrix
            # =====================================

            cm = confusion_matrix(
                self.y_test,
                y_pred
            )

            disp = ConfusionMatrixDisplay(cm)

            disp.plot()

            plt.savefig(
                REPORTS_DIR / "confusion_matrix.png",
                dpi=300,
                bbox_inches="tight"
            )

            plt.close()

            logger.info("Confusion Matrix Saved")

            logger.info("=" * 60)

            return metrics

        except Exception as e:

            raise CustomException(e, sys)


# ====================================================
# Testing
# ====================================================

if __name__ == "__main__":

    from src.utils import load_object
    from src.data_ingestion import DataIngestion
    from src.data_validation import DataValidation
    from src.data_transformation import DataTransformation
    from configs.config import PIPELINE_PATH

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

    pipeline = load_object(PIPELINE_PATH)

    evaluator = ModelEvaluation(

        pipeline,

        X_test,

        y_test

    )

    evaluator.evaluate()