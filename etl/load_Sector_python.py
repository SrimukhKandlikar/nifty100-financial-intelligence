import pandas as pd
from sqlalchemy import create_engine

# PostgreSQL connection
engine = create_engine(
    "postgresql+psycopg2://postgres:Tychi%402006@localhost:5432/nifty100_dw"
)

# CSV path
file_path = r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\sector_mapping.csv"

# Read CSV
df = pd.read_csv(file_path)

# Rename columns
df.columns = ["company_id", "sector_name"]

print(df.head())
print("Rows in dataframe:", len(df))

# Load into PostgreSQL
df.to_sql(
    "sector_mapping",
    engine,
    schema="public",
    if_exists="replace",
    index=False
)

# VERIFY IMMEDIATELY FROM DATABASE
verify_df = pd.read_sql("SELECT COUNT(*) FROM sector_mapping", engine)

print("\nRows loaded into PostgreSQL:")
print(verify_df)

print("\nsector_mapping loaded successfully ✔")