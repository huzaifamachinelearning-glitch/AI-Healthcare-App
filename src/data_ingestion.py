"""
====================================================
Data Ingestion Module
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""

import sys
import pandas as pd

from configs.config import RAW_DATA_PATH
from src.utils import logger, CustomException


class DataIngestion:
    """
    Load dataset from source.
    """

    def __init__(self, data_path=RAW_DATA_PATH):

        self.data_path = data_path

    def load_data(self):
        """
        Load CSV dataset.
        """

        try:

            logger.info("=" * 60)
            logger.info("Starting Data Ingestion...")
            logger.info(f"Reading dataset from : {self.data_path}")

            df = pd.read_csv(self.data_path)

            logger.info(f"Dataset Loaded Successfully")
            logger.info(f"Dataset Shape : {df.shape}")

            logger.info("=" * 60)

            return df

        except Exception as e:

            raise CustomException(e, sys)


if __name__ == "__main__":

    ingestion = DataIngestion()

    dataframe = ingestion.load_data()

    print(dataframe.head())