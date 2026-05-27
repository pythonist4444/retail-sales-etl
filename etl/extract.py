import pandas as pd
from pathlib import Path

def load_raw_data():
    data_path = Path(__file__).resolve().parent.parent / "data" / "retail_sales_dataset.csv"
    df = pd.read_csv(data_path)
    return df

if __name__ == "__main__":
    df = load_raw_data()
    print("Shape:", df.shape)
    print(df.head())
    print(df.info())