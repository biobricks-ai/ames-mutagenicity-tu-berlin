import pandas as pd
import os
import sys

def test_brick():
    print("Running brick validation...")
    
    # Check if files exist
    files = [
        "brick/data.parquet",
        ".bb/brick.jsonld",
        ".bb/provenance.jsonld",
        ".bb/datapackage.json"
    ]
    
    for f in files:
        if not os.path.exists(f):
            print(f"ERROR: Missing file {f}")
            sys.exit(1)
            
    # Check parquet content
    try:
        df = pd.read_parquet("brick/data.parquet")
        print(f"Loaded parquet with {len(df)} rows.")
        if len(df) == 0:
            print("ERROR: Dataset is empty")
            sys.exit(1)
            
        required_cols = ["CAS_NO", "Activity", "Canonical_Smiles"]
        for col in required_cols:
            if col not in df.columns:
                print(f"ERROR: Missing column {col}")
                sys.exit(1)
                
    except Exception as e:
        print(f"ERROR: Failed to read parquet: {e}")
        sys.exit(1)
        
    print("Validation passed!")

if __name__ == "__main__":
    test_brick()
