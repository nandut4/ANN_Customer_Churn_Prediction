import sys
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from src.utils.logger import logger
from src.utils.exception import CustomException

from src.entity.config_entity import DataIngestionConfig
from src.entity.artifact_entity import DataIngestionArtifact

class DataIngestion:
    def __init__(self, config: DataIngestionConfig):
        self.config = config
        logger.info("Data Ingestion Component Initialized.")
    
    def _read_data(self) -> pd.DataFrame:

        try:

            logger.info(
                f"Reading dataset from {self.config.raw_data_path}"
            )

            df = pd.read_csv(self.config.raw_data_path)

            logger.info(
                f"Dataset loaded successfully. Shape: {df.shape}"
            )

            return df

        except Exception as e:

            raise CustomException(e, sys)
        

    def _create_artifact_directory(self):

        try:

            logger.info("Creating artifacts directory")

            artifacts_path = Path(self.config.artifacts_dir)

            artifacts_path.mkdir(parents=True, exist_ok=True)

            logger.info(
                f"Artifacts directory created at {artifacts_path}"
            )

            return artifacts_path

        except Exception as e:

            raise CustomException(e, sys)
        
    def _save_raw_data(

        self,

        df: pd.DataFrame,

        artifacts_path: Path

    ):
        try:

            raw_file_path = artifacts_path / "raw.csv"

            logger.info(
                f"Saving raw dataset to {raw_file_path}"
            )

            df.to_csv(raw_file_path, index=False)

            logger.info(
                f"Raw dataset saved successfully."
            )

            return raw_file_path

        except Exception as e:

            raise CustomException(e, sys)
        
    def _split_data(

        self,

        df: pd.DataFrame
    ):
        try:

            logger.info("Splitting dataset")

            train_df, test_df = train_test_split(

                df,

                test_size=self.config.test_size,

                random_state=self.config.random_state

            )

            logger.info(

                f"Train Shape: {train_df.shape}"

            )

            logger.info(

                f"Test Shape: {test_df.shape}"

            )

            return train_df, test_df

        except Exception as e:

            raise CustomException(e, sys)
        
    def _save_split_data(

        self,

        train_df,

        test_df,

        artifacts_path
    ):
        try:

            train_file = artifacts_path / "train.csv"

            test_file = artifacts_path / "test.csv"

            logger.info("Saving train dataset...")

            train_df.to_csv(

                train_file,

                index=False

            )

            logger.info("Saving test dataset...")

            test_df.to_csv(

                test_file,

                index=False

            )

            logger.info("Train/Test files saved.")

            return train_file, test_file

        except Exception as e:

            raise CustomException(e, sys)
        
    def _create_artifact(

        self,

        raw_file,

        train_file,

        test_file,

        train_df,

        test_df
    ):
        return DataIngestionArtifact(

            raw_file_path=str(raw_file),

            train_file_path=str(train_file),

            test_file_path=str(test_file),

            train_rows=train_df.shape[0],

            test_rows=test_df.shape[0],

            is_completed=True
        )
    def initiate_data_ingestion(self):
        try:

            logger.info(

                "Starting Data Ingestion"

            )

            df = self._read_data()

            artifacts_path = self._create_artifact_directory()

            raw_file = self._save_raw_data(

                df,

                artifacts_path

            )

            train_df, test_df = self._split_data(df)

            train_file, test_file = self._save_split_data(

                train_df,

                test_df,

                artifacts_path

            )

            artifact = self._create_artifact(

                raw_file,

                train_file,

                test_file,

                train_df,

                test_df

            )

            logger.info(

                "Data Ingestion Completed Successfully"

            )

            return artifact

        except Exception as e:

            raise CustomException(e, sys)