import pandas as pd

def clean_data(df):
    # 1. Standardize column names
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    
    # 2. Convert data types
    df['date'] = pd.to_datetime(df['date'])
    df['quantity'] = df['quantity'].astype(int)
    df['price_per_unit'] = df['price_per_unit'].astype(float)
    df['total_amount'] = df['total_amount'].astype(float)
    
    # 3. Remove duplicates
    df = df.drop_duplicates(subset=['transaction_id', 'customer_id', 'product_category', 'date'])
    
    return df

def create_dimensions(df):
    # Customer dimension
    dim_customer = df[['customer_id', 'gender', 'age']].drop_duplicates().reset_index(drop=True)
    dim_customer['customer_id_surrogate'] = dim_customer.index + 1
    
    # Product dimension
    dim_product = df[['product_category']].drop_duplicates().reset_index(drop=True)
    dim_product['product_id'] = dim_product.index + 1
    
    # Date dimension
    dim_date = df[['date']].drop_duplicates().reset_index(drop=True)
    dim_date['date_id'] = dim_date.index + 1
    dim_date['year'] = dim_date['date'].dt.year
    dim_date['month'] = dim_date['date'].dt.month
    dim_date['day'] = dim_date['date'].dt.day
    dim_date['weekday'] = dim_date['date'].dt.day_name()
    
    
    return dim_customer, dim_product, dim_date

if __name__ == "__main__":
    from extract import load_raw_data
    
    # Load raw data
    df = load_raw_data()
    print('Cleaning data...')
    df_clean = clean_data(df)
    print('Cleaned data info...')
    print('\n', df_clean.info())
    print(df_clean.head())
    
    # Create dimension tables
    print('Creating dimensions...')
    dim_customer, dim_product, dim_date = create_dimensions(df_clean)
    
    # Print samples
    print("\nCustomer dimension sample:")
    print(dim_customer.head())
    
    print("\nProduct dimension sample:")
    print(dim_product.head())
    
    print("\nDate dimension sample:")
    print(dim_date.head())