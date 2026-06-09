import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:Tychi%402006@localhost:5432/bluestock_dw"
)

print("PostgreSQL connection successful!")

# =========================
# STEP 1: GET ALL SYMBOLS
# =========================
fact_tables = [
    "fact_balance_sheet",
    "fact_profit_loss",
    "fact_cash_flow",
    "fact_analysis"
]

symbols = set()

for table in fact_tables:
    df = pd.read_sql(f"SELECT DISTINCT symbol FROM {table}", engine)
    symbols.update(df["symbol"].str.strip().unique())

symbols_df = pd.DataFrame({"symbol": list(symbols)})

print(f"Total symbols extracted: {len(symbols_df)}")

# =========================
# STEP 2: BUILD MINIMAL DIM TABLE
# =========================
dim_company = symbols_df.copy()

dim_company["company_name"] = dim_company["symbol"]
dim_company["sector"] = None
dim_company["sub_sector"] = None
dim_company["company_logo"] = None
dim_company["website"] = None
dim_company["nse_profile"] = None
dim_company["bse_profile"] = None
dim_company["face_value"] = None
dim_company["book_value"] = None
dim_company["about_company"] = None

# column order fix
dim_company = dim_company[
    [
        "symbol",
        "company_name",
        "sector",
        "sub_sector",
        "company_logo",
        "website",
        "nse_profile",
        "bse_profile",
        "face_value",
        "book_value",
        "about_company"
    ]
]

# =========================
# STEP 3: REPLACE SAFELY
# =========================
dim_company.to_sql(
    "dim_company",
    engine,
    if_exists="replace",
    index=False
)

print("dim_company rebuilt successfully ✔")
print(f"Final dim_company rows: {len(dim_company)}")