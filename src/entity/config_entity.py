from dataclasses import dataclass

@dataclass
class DataIngestionConfig:

    raw_data_path: str

    train_data_path: str
    
    test_data_path: str

@dataclass
class TrainingConfig:

    epochs: int

    batch_size: int

    learning_rate: float

    optimizer: str