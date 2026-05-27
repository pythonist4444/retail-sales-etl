import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy import text
from dotenv import load_dotenv
import os
from transform import clean_data, create_dimensions
from extract import load_raw_data


# Load .env variables from config directory
dotenv_path = os.path.join(os.path.dirname(__file__), "../config/.env")
load_dotenv(dotenv_path)
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT", "5432")  # Default to 5432 if not set
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Debugging: Print environment variables
# print(f"DB_HOST: {DB_HOST}, DB_PORT: {DB_PORT}, DB_NAME: {DB_NAME}, DB_USER: {DB_USER}, DB_PASSWORD: {DB_PASSWORD}")


# Connect to Postgres
engine = create_engine(f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

def create_tables():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS dim_date (
            date_id SERIAL PRIMARY KEY,
            full_date DATE NOT NULL,
            year INT,
            month INT,
            day INT,
            weekday VARCHAR(10)
        );
        CREATE TABLE IF NOT EXISTS dim_customer (
            customer_id SERIAL PRIMARY KEY,
            source_customer_id VARCHAR(50),
            gender VARCHAR(10),
            age INT
        );
        CREATE TABLE IF NOT EXISTS dim_product (
            product_id SERIAL PRIMARY KEY,
            product_category VARCHAR(100)
        );
        CREATE TABLE IF NOT EXISTS fact_sales (
            sales_id SERIAL PRIMARY KEY,
            transaction_id VARCHAR(50),
            date_id INT REFERENCES dim_date(date_id),
            customer_id INT REFERENCES dim_customer(customer_id),
            product_id INT REFERENCES dim_product(product_id),
            quantity INT,
            price_per_unit NUMERIC(10,2),
            total_amount NUMERIC(10,2)
        );
        """))
        
def load_data():
    # Load and clean data
    df_raw = load_raw_data()
    df_clean = clean_data(df_raw)
    
    # Create dimensions
    dim_customer, dim_product, dim_date = create_dimensions(df_clean)
    
    # Insert dimension tables
    # dim_date.to_sql('dim_date', engine, if_exists='append', index=False)
    dim_date.to_sql('dim_date', engine, if_exists='append', index=False)
    with engine.connect() as conn:
        conn.execute(text("ALTER TABLE dim_date ADD CONSTRAINT dim_date_pkey PRIMARY KEY (date_id);"))
    dim_customer.rename(columns={'customer_id': 'source_customer_id'}, inplace=True)
    dim_customer.to_sql('dim_customer', engine, if_exists='append', index=False)
    dim_product.to_sql('dim_product', engine, if_exists='append', index=False)
    
    
    
    # Prepare Fact table
    df_fact = df_clean.merge(
        dim_customer[['source_customer_id', 'customer_id_surrogate']], 
        left_on='customer_id', # column from df_clean
        right_on='source_customer_id',  # column from dim_customer
        how='left'
    )
    df_fact = df_fact.merge(
        dim_product[['product_category', 'product_id']],
        on='product_category', how='left'
    )
    df_fact = df_fact.merge(
        dim_date[['full_date', 'date_id']],
        left_on='date', right_on='full_date', how='left'
    )
    
    fact_sales = df_fact[[
        'transaction_id',
        'date_id',
        'customer_id_surrogate', # surrogate key
        'product_id',
        'quantity',
        'price_per_unit',
        'total_amount'
    ]].copy()
    
    fact_sales.rename(
        columns={'customer_id_surrogate': 'customer_id'}, 
        inplace=True)
    # Insert fact table
    fact_sales.to_sql('fact_sales', engine, if_exists='replace', index=False)
    print('Fact table and dimensions loaded successfully!')
    
if __name__ == "__main__":
    create_tables()
    load_data()