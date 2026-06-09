import pandas as pd
from sqlalchemy import create_engine

# =========================
# DB CONNECTION
# =========================
engine = create_engine(
    "postgresql+psycopg2://postgres:Tychi%402006@localhost:5432/bluestock_dw"
)

print("PostgreSQL connection successful!")

# =========================
# LOAD DIM COMPANY SYMBOLS
# =========================
dim_df = pd.read_sql("SELECT symbol FROM dim_company", engine)
valid_symbols = set(dim_df["symbol"].unique())

print(f"Total valid companies in dim_company: {len(valid_symbols)}")

# =========================
# FUNCTION TO CHECK ORPHANS
# =========================
def check_orphans(table_name):
    df = pd.read_sql(f"SELECT symbol FROM {table_name}", engine)

    total_rows = len(df)
    orphan_rows = df[~df["symbol"].isin(valid_symbols)]

    print("\n----------------------------")
    print(f"Table: {table_name}")
    print(f"Total Rows: {total_rows}")
    print(f"Orphan Rows (invalid symbols): {len(orphan_rows)}")

    if len(orphan_rows) > 0:
        print("Sample orphan symbols:")
        print(orphan_rows["symbol"].unique()[:10])
    else:
        print("No orphan symbols ✔")

# =========================
# CHECK ALL FACT TABLES
# =========================
fact_tables = [
    "fact_balance_sheet",
    "fact_profit_loss",
    "fact_cash_flow",
    "fact_analysis"
]

for table in fact_tables:
    check_orphans(table)