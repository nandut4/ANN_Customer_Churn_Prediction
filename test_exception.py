import sys

from src.utils.logger import logger
from src.utils.exception import CustomException


def divide():

    try:

        a = 10

        b = 0

        print(a / b)

    except Exception as e:

        custom_error = CustomException(e, sys)

        logger.error(custom_error)

        raise custom_error
    
divide()