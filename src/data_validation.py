"""
====================================================
Data Validation Module
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""

import sys
import pandas as pd

from configs.config import TARGET_COLUMN
from src.utils import logger, CustomException


class DataValidation:
    """
    Validate Dataset Before Training
    """

    def __init__(self, dataframe: pd.DataFrame):

        self.df = dataframe

    # ====================================================
    # Validate Dataset
    # ====================================================

    def validate(self):

        try:

            logger.info("=" * 60)
            logger.info("Starting Data Validation...")
            logger.info("=" * 60)

            # -------------------------------
            # Shape
            # -------------------------------

            logger.info(f"Dataset Shape : {self.df.shape}")

            # -------------------------------
            # Missing Values
            # -------------------------------

            missing = self.df.isnull().sum()

            logger.info("\nMissing Values")

            logger.info(f"\n{missing}")

            # -------------------------------
            # Duplicate Rows
            # -------------------------------

            duplicates = self.df.duplicated().sum()

            logger.info(f"\nDuplicate Rows : {duplicates}")

            # -------------------------------
            # Target Column
            # -------------------------------

            if TARGET_COLUMN not in self.df.columns:

                raise Exception(
                    f"{TARGET_COLUMN} column not found."
                )

            logger.info(f"\nTarget Column Found : {TARGET_COLUMN}")

            # -------------------------------
            # Data Types
            # -------------------------------

            logger.info("\nData Types")

            logger.info(f"\n{self.df.dtypes}")

            # -------------------------------
            # Class Distribution
            # -------------------------------

            logger.info("\nTarget Distribution")

            logger.info(
                f"\n{self.df[TARGET_COLUMN].value_counts()}"
            )

            logger.info("=" * 60)

            logger.info("Data Validation Completed Successfully")

            logger.info("=" * 60)

            return True

        except Exception as e:

            raise CustomException(e, sys)


if __name__ == "__main__":

    from src.data_ingestion import DataIngestion

    ingestion = DataIngestion()

    df = ingestion.load_data()

    validator = DataValidation(df)

    validator.validate()
    