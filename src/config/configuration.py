from src.utils.common import read_yaml
from src.utils.logger import logger
from src.utils.exception import CustomException
from src.entity.config_entity import *
from src.constants import CONFIG_FILE_PATH

import sys


class ConfigurationManager:

    def __init__(self):

        try:

            logger.info("Loading Configuration File")

            #self.config = read_yaml("config/config.yaml")

            self.config = read_yaml(CONFIG_FILE_PATH)

            logger.info("Configuration Loaded Successfully")

        except Exception as e:

            raise CustomException(e, sys)

    def get_data_ingestion_config(self):

        config = DataIngestionConfig(

            raw_data_path=self.config["paths"]["raw_data"],

            train_data_path="artifacts/train.csv",

            test_data_path="artifacts/test.csv"
        )

        return config