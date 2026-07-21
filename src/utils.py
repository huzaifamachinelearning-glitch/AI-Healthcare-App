"""
====================================================
Utility Functions
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""

import os
import sys
import joblib
import logging

# ====================================================
# Logging Configuration
# ====================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# ====================================================
# Custom Exception
# ====================================================

class CustomException(Exception):
    """
    Custom Exception Class
    """

    def __init__(self, error_message, error_detail: sys):

        self.error_message = self.get_error_message(
            error_message,
            error_detail
        )

        super().__init__(self.error_message)

    @staticmethod
    def get_error_message(error_message, error_detail: sys):

        _, _, exc_tb = error_detail.exc_info()

        file_name = exc_tb.tb_frame.f_code.co_filename

        line_number = exc_tb.tb_lineno

        return (
            f"\nError occurred in Python script : {file_name}"
            f"\nLine Number : {line_number}"
            f"\nError Message : {str(error_message)}"
        )


# ====================================================
# Save Object
# ====================================================

def save_object(file_path, obj):
    """
    Save any Python object using Joblib.
    """

    try:

        directory = os.path.dirname(file_path)

        os.makedirs(directory, exist_ok=True)

        joblib.dump(obj, file_path)

        logger.info(f"Object saved successfully -> {file_path}")

    except Exception as e:

        raise CustomException(e, sys)


# ====================================================
# Load Object
# ====================================================

def load_object(file_path):
    """
    Load Joblib Object
    """

    try:

        obj = joblib.load(file_path)

        logger.info(f"Object loaded successfully -> {file_path}")

        return obj

    except Exception as e:

        raise CustomException(e, sys)


# ====================================================
# Display Dataset Information
# ====================================================

def dataset_info(df):
    """
    Print dataset information.
    """

    logger.info("=" * 60)

    logger.info(f"Shape : {df.shape}")

    logger.info(f"Columns : {list(df.columns)}")

    logger.info(f"Missing Values :\n{df.isnull().sum()}")

    logger.info(f"Duplicate Rows : {df.duplicated().sum()}")

    logger.info("=" * 60)


# ====================================================
# Create Directory
# ====================================================

def create_directory(path):
    """
    Create directory if not exists.
    """

    try:

        os.makedirs(path, exist_ok=True)

        logger.info(f"Directory Created : {path}")

    except Exception as e:

        raise CustomException(e, sys)