import logging
from datetime import datetime

from src.constants import LOG_DIR

# Create logs directory
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Create log file
LOG_FILE = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

LOG_FILE_PATH = LOG_DIR / LOG_FILE

logging.basicConfig(
    filename=LOG_FILE_PATH,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)