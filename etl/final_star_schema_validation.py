import pandas as pd
from sqlalchemy import create_engine

# =========================
# CONNECTION
# =========================
engine = create_engine(
    "postgresql+psycopg2://postgres:Tychi%402006@localhost:5432/bluestock_dw"
)

print("PostgreSQL connection successful!")

# =========================
# LOAD DIM SYMBOLS
# =========================
dim = pd.read_sql("SELECT symbol FROM dim_company", engine)
valid_symbols = set(dim["symbol"].unique())

print(f"Dim companies: {len(valid_symbols)}")

# =========================
# FACT TABLES CHECK
# =========================
fact_tables = [
    "fact_balance_sheet",
    "fact_profit_loss",
    "fact_cash_flow",
    "fact_analysis"
]

total_orphans = 0

for table in fact_tables:
    df = pd.read_sql(f"SELECT symbol FROM {table}", engine)

    total_rows = len(df)
    orphan_df = df[~df["symbol"].isin(valid_symbols)]

    orphan_count = len(orphan_df)
    total_orphans += orphan_count

    print("\n----------------------------")
    print(f"Table: {table}")
    print(f"Total Rows: {total_rows}")
    print(f"Orphans: {orphan_count}")

    if orphan_count > 0:
        print("Sample Orphans:")
        print(orphan_df["symbol"].unique()[:10])
    else:
        print("No orphans ✔")

# =========================
# FINAL SUMMARY
# =========================
print("\n============================")
print("FINAL STAR SCHEMA REPORT")
print("============================")

if total_orphans == 0:
    print("STATUS: STAR SCHEMA VALID ✔")
    print("READY FOR POWER BI ✔")
else:
    print("STATUS: ISSUES FOUND ❌")
    print(f"Total Orphans: {total_orphans}")