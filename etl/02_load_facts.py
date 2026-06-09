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
# COMMON CLEAN FUNCTION
# =========================
def load_table(file_path, table_name):
    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip().str.lower()
    df.rename(columns={"company_id": "symbol"}, inplace=True)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"{table_name} loaded successfully ✔")


# =========================
# FACT TABLES
# =========================

load_table(
    "C:/Users/Dell/village_api/nifty100_financial_intelligence/data/clean/clean_balancesheet_dedup.csv",
    "fact_balance_sheet"
)

load_table(
    "C:/Users/Dell/village_api/nifty100_financial_intelligence/data/clean/clean_profitandloss.csv",
    "fact_profit_loss"
)

load_table(
    "C:/Users/Dell/village_api/nifty100_financial_intelligence/data/clean/clean_cashflow.csv",
    "fact_cash_flow"
)

load_table(
    "C:/Users/Dell/village_api/nifty100_financial_intelligence/data/clean/clean_analysis.csv",
    "fact_analysis"
)