import pandas as pd
import os

input_path = "download/Mutagenicity_N6512.csv"
output_path = "brick/data.parquet"

def build_brick():
    # Read CSV
    df = pd.read_csv(input_path)
    
    # Basic cleanup: strip whitespace from string columns
    df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
    
    # Save to parquet
    df.to_parquet(output_path, index=False)
    print(f"Converted {input_path} to {output_path}")
    print(f"Columns: {df.columns.tolist()}")
    print(f"Shape: {df.shape}")

if __name__ == "__main__":
    build_brick()
