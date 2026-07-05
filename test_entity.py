from src.entity.config_entity import DataIngestionConfig

config = DataIngestionConfig(

raw_data_path="data/raw/customer.csv",

train_data_path="artifacts/train.csv",

test_data_path="artifacts/test.csv"

)

print(config)