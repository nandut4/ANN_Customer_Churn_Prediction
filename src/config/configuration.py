import sys

from src.utils.common import read_yaml
from src.utils.logger import logger
from src.utils.exception import CustomException
from src.entity.config_entity import DataIngestionConfig
from src.constants import CONFIG_FILE_PATH


class ConfigurationManager:

    def __init__(self):

        try:
            logger.info("Loading configuration file...")

            self.config = read_yaml(CONFIG_FILE_PATH)

            logger.info("Configuration loaded successfully.")

        except Exception as e:
            raise CustomException(e, sys)

    def get_data_ingestion_config(self):

        try:

            logger.info("Creating Data Ingestion Configuration")

            data_ingestion_config = DataIngestionConfig(

                raw_data_path=self.config["paths"]["raw_data"],

                artifacts_dir=self.config["paths"]["artifacts_dir"],

                test_size=self.config["data_ingestion"]["test_size"],

                random_state=self.config["data_ingestion"]["random_state"]

            )

            logger.info("Data Ingestion Configuration created successfully.")

            return data_ingestion_config

        except Exception as e:
            raise CustomException(e, sys)