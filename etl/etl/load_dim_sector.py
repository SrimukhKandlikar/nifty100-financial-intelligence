import pandas as pd
from sqlalchemy import create_engine

# =========================================
# POSTGRES CONNECTION
# =========================================

engine = create_engine(
    "postgresql+psycopg2://postgres:Tychi%402006@localhost:5432/bluestock_dw"
)

print("PostgreSQL connection successful!")

# =========================================
# LOAD SECTOR MAPPING FILE
# =========================================

df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\sector_mapping.csv"
)

# =========================================
# CREATE DIM_SECTOR
# =========================================

dim_sector = pd.DataFrame({
    "sector_name": sorted(df["sector"].unique())
})

# Create sector_id
dim_sector["sector_id"] = range(1, len(dim_sector) + 1)

# Reorder columns
dim_sector = dim_sector[["sector_id", "sector_name"]]

# =========================================
# LOAD INTO POSTGRESQL
# =========================================

dim_sector.to_sql(
    "dim_sector",
    engine,
    if_exists="replace",
    index=False
)

print("dim_sector loaded successfully ✔")

print("\nPreview:")
print(dim_sector)