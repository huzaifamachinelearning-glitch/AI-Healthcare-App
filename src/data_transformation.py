"""
====================================================
Data Transformation Module
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""

import sys
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler,
    LabelEncoder
)
from sklearn.model_selection import train_test_split

from configs.config import (
    TARGET_COLUMN,
    TEST_SIZE,
    RANDOM_STATE
)

from src.utils import (
    logger,
    CustomException,
    save_object
)

from configs.config import (
    PIPELINE_PATH,
    TARGET_ENCODER_PATH
)


class DataTransformation:

    def __init__(self, dataframe: pd.DataFrame):

        self.df = dataframe

    # --------------------------------------------------

    def initiate_transformation(self):

        try:

            logger.info("=" * 60)
            logger.info("Starting Data Transformation...")
            logger.info("=" * 60)

            # ----------------------------------------
            # Features & Target
            # ----------------------------------------

            X = self.df.drop(TARGET_COLUMN, axis=1)

            y = self.df[TARGET_COLUMN]

            # ----------------------------------------
            # Encode Target
            # ----------------------------------------

            target_encoder = LabelEncoder()

            y = target_encoder.fit_transform(y)

            # ----------------------------------------
            # Column Identification
            # ----------------------------------------

            numerical_columns = X.select_dtypes(
                include=["int64", "float64"]
            ).columns.tolist()

            categorical_columns = X.select_dtypes(
                include=["object"]
            ).columns.tolist()

            logger.info(f"Numerical Columns : {numerical_columns}")

            logger.info(f"Categorical Columns : {categorical_columns}")

            # ----------------------------------------
            # Preprocessor
            # ----------------------------------------

            preprocessor = ColumnTransformer(

                transformers=[

                    (

                        "num",

                        StandardScaler(),

                        numerical_columns

                    ),

                    (

                        "cat",

                        OneHotEncoder(
                            handle_unknown="ignore"
                        ),

                        categorical_columns

                    )

                ]

            )

            # ----------------------------------------
            # ----------------------------------------
            # Train Test Split
            # ----------------------------------------

            X_train, X_test, y_train, y_test = train_test_split(

                X,

                y,

                test_size=TEST_SIZE,

                random_state=RANDOM_STATE,

                stratify=y

            )

            logger.info("Transformation Completed Successfully")

            return (

                X_train,

                X_test,
            
                y_train,

                y_test,

                preprocessor,

                target_encoder

            )
            # ----------------------------------------
            # Fit Preprocessor
            # ----------------------------------------

            X_train = preprocessor.fit_transform(X_train)

            X_test = preprocessor.transform(X_test)

            # ----------------------------------------
            # Save Artifacts
            # ----------------------------------------

            logger.info("Transformation Completed Successfully")

            return (

                X_train,

                X_test,

                y_train,

                y_test,

                preprocessor,

                target_encoder

            )

        except Exception as e:

            raise CustomException(e, sys)


if __name__ == "__main__":

    from src.data_ingestion import DataIngestion

    from src.data_validation import DataValidation

    ingestion = DataIngestion()

    df = ingestion.load_data()

    validator = DataValidation(df)

    validator.validate()

    transformer = DataTransformation(df)

    X_train, X_test, y_train, y_test, preprocessor, target_encoder = (
    transformer.initiate_transformation()
)

    print(X_train.shape)

    print(X_test.shape)

   