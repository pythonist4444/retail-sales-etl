# Retail Sales Dataset ETL Pipeline

This repository contains an ETL pipeline for transforming a retail sales dataset into a format suitable for analysis. The pipeline consists of three main components: extract, transform, and load.

## Extract

The `extract.py` module contains a function [load_raw_data()](cci:1://file:///Users/abdulafeez/Downloads/Portfolio%20Projects/DE%20Projects/retail_sales_etl/etl/extract.py:3:0-6:13) that loads the raw dataset from a CSV file into a pandas DataFrame. The dataset contains information about retail sales, including transaction details, customer demographics, and product information.

## Transform

The `transform.py` module contains a function [clean_data()](cci:1://file:///Users/abdulafeez/Downloads/Portfolio%20Projects/DE%20Projects/retail_sales_etl/etl/transform.py:2:0-15:13) that performs data cleaning and transformation tasks on the raw data. It standardizes column names, converts data types, removes duplicates, and performs other necessary data manipulations.

The `transform.py` module also contains a function [create_dimensions()](cci:1://file:///Users/abdulafeez/Downloads/Portfolio%20Projects/DE%20Projects/retail_sales_etl/etl/transform.py:17:0-35:46) that creates dimension tables for customer, product, and date. These tables are used to enrich the sales data and improve analysis capabilities.

## Load

The `load.py` module contains a function [load_data()](cci:1://file:///Users/abdulafeez/Downloads/Portfolio%20Projects/DE%20Projects/retail_sales_etl/etl/load.py:58:0-108:59) that loads the transformed data into a PostgreSQL database. It creates the necessary tables using SQL statements and inserts the data from the transformed DataFrame into the respective tables.

## Usage

To run the ETL pipeline, follow these steps:

1. Install the required dependencies by running `pip install -r requirements.txt`.
2. Create a `.env` file in the `config` directory and define the necessary environment variables, including the database connection details.
3. Run the ETL pipeline by executing `python etl/load.py`.

Note: The ETL pipeline assumes that the [data](cci:1://file:///Users/abdulafeez/Downloads/Portfolio%20Projects/DE%20Projects/retail_sales_etl/etl/load.py:58:0-108:59) directory contains the raw dataset file `retail_sales_dataset.csv`.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.