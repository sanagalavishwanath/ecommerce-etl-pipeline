from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data
from utils.logger import setup_logger

logger=setup_logger()


def main():
    limit=int(input("enter the number of products"))
    raw_data=extract_data(limit)
    transformed_data=transform_data(raw_data)
    load_data(transformed_data)
    logger.info("ETL Pipeline Completed Successfully.")

if __name__ == "__main__":
    main()