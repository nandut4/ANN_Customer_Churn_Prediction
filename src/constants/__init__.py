from pathlib import Path
import os
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

CONFIG_DIR = PROJECT_ROOT / "config"

DATA_DIR = PROJECT_ROOT / "data"

ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"

LOG_DIR = PROJECT_ROOT / "logs"

MODEL_DIR = PROJECT_ROOT / "models"

CONFIG_FILE_PATH = CONFIG_DIR / "config.yaml"