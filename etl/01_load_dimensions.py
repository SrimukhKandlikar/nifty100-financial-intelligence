import pandas as pd
from sqlalchemy import create_engine

# =========================
# POSTGRES CONNECTION
# =========================
engine = create_engine(
    "postgresql+psycopg2://postgres:Tychi%402006@localhost:5432/bluestock_dw"
)

print("PostgreSQL connection successful!")

# =========================
# STEP 1: COLLECT ALL SYMBOLS FROM FACT TABLES
# =========================
fact_tables = [
    "fact_balance_sheet",
    "fact_profit_loss",
    "fact_cash_flow",
    "fact_analysis"
]

all_symbols = set()

for table in fact_tables:
    df = pd.read_sql(f"SELECT symbol FROM {table}", engine)
    all_symbols.update(df["symbol"].dropna().unique())

print(f"Total unique symbols from facts: {len(all_symbols)}")

# =========================
# STEP 2: LOAD ORIGINAL COMPANY MASTER (RAW SOURCE)
# =========================
companies_df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_companies.csv"
)

companies_df.columns = companies_df.columns.str.strip().str.lower()
companies_df.rename(columns={"id": "symbol"}, inplace=True)

# =========================
# STEP 3: FILTER ONLY VALID SYMBOLS
# =========================
dim_company = companies_df[
    companies_df["symbol"].isin(all_symbols)
].copy()

# =========================
# STEP 4: CLEAN STRUCTURE
# =========================
dim_company = dim_company[
    [
        "symbol",
        "company_name",
        "company_logo",
        "website",
        "nse_profile",
        "bse_profile",
        "face_value",
        "book_value",
        "about_company"
    ]
]

dim_company["sector"] = None
dim_company["sub_sector"] = None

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
# STEP 5: LOAD INTO POSTGRES (REPLACE)
# =========================
dim_company.to_sql(
    "dim_company",
    engine,
    if_exists="replace",
    index=False
)

print("dim_company rebuilt successfully ✔")
print(f"Final company count: {len(dim_company)}")