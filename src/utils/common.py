import yaml

from src.utils.logger import logger
from src.utils.exception import CustomException

import sys


def read_yaml(file_path):

    try:

        logger.info(f"Reading YAML file: {file_path}")

        with open(file_path, "r") as yaml_file:

            content = yaml.safe_load(yaml_file)

            logger.info("YAML file loaded successfully")

            return content

    except Exception as e:

        logger.error("Failed to read YAML file")

        raise CustomException(e, sys)