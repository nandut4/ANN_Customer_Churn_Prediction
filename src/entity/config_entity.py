from dataclasses import dataclass


@dataclass
class DataIngestionConfig:
    raw_data_path: str
    artifacts_dir: str
    test_size: float
    random_state: int


@dataclass
class TrainingConfig:
    epochs: int
    batch_size: int
    learning_rate: float
    optimizer: str