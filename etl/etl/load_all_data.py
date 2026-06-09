import pandas as pd
from sqlalchemy import create_engine, text
import os

# -----------------------------
# DB CONNECTION
# -----------------------------
DB_URL = "postgresql+psycopg2://postgres:Tychi%402006@localhost:5432/nifty100_dw"
engine = create_engine(DB_URL)

# -----------------------------
# PATH (FINAL COMPANIES FILE)
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "..", "data", "processed", "final_companies.csv")

print("Loading dim_company...")
print("Looking for:", DATA_PATH)

companies = pd.read_csv(DATA_PATH)

# -----------------------------
# FIX COLUMN NAME MISMATCH
# CSV has 'id' but DB uses 'company_id'
# -----------------------------
if "id" in companies.columns:
    companies = companies.rename(columns={"id": "company_id"})

# -----------------------------
# UPSERT FUNCTION
# -----------------------------
def upsert(df, table_name, conflict_cols):
    cols = list(df.columns)

    insert_cols = ",".join(cols)
    values_cols = ",".join([f":{c}" for c in cols])

    update_cols = ",".join(
        [f"{c}=EXCLUDED.{c}" for c in cols if c not in conflict_cols]
    )

    query = f"""
    INSERT INTO {table_name} ({insert_cols})
    VALUES ({values_cols})
    ON CONFLICT ({",".join(conflict_cols)})
    DO UPDATE SET {update_cols};
    """

    with engine.begin() as conn:
        conn.execute(text(query), df.to_dict(orient="records"))

# -----------------------------
# LOAD DIM COMPANY
# -----------------------------
upsert(companies, "dim_company", ["company_id"])

print("dim_company loaded successfully")

# -----------------------------
# LOAD FACT PROFIT LOSS
# -----------------------------
# -----------------------------
# LOAD FACT PROFIT LOSS
# -----------------------------
print("Loading fact_profit_loss...")

print("Loading fact_profit_loss...")

profit_loss_path = os.path.join(BASE_DIR, "..", "..", "data", "processed", "final_profitandloss.csv")
profit_loss = pd.read_csv(profit_loss_path)

# clean column names
profit_loss.columns = profit_loss.columns.str.strip()

# 🚨 REMOVE THIS COLUMN COMPLETELY (IMPORTANT)
if "id" in profit_loss.columns:
    profit_loss = profit_loss.drop(columns=["id"])

# ensure correct type
profit_loss["company_id"] = profit_loss["company_id"].astype(str)

# safety: remove duplicate columns
profit_loss = profit_loss.loc[:, ~profit_loss.columns.duplicated()]

# run upsert
upsert(profit_loss, "fact_profit_loss", ["company_id", "year"])

print("fact_profit_loss loaded successfully")
# -----------------------------
# LOAD FACT BALANCE SHEET
# -----------------------------
print("Loading fact_balance_sheet...")

balance_sheet_path = os.path.join(
    BASE_DIR,
    "..",
    "..",
    "data",
    "processed",
    "final_balancesheet.csv"
)

balance_sheet = pd.read_csv(balance_sheet_path)

# REMOVE unwanted CSV id column
if "id" in balance_sheet.columns:
    balance_sheet = balance_sheet.drop(columns=["id"])

# REMOVE duplicate columns if any
balance_sheet = balance_sheet.loc[:, ~balance_sheet.columns.duplicated()]

upsert(balance_sheet, "fact_balance_sheet", ["company_id", "year"])

print("fact_balance_sheet loaded successfully")
# -----------------------------
# LOAD FACT CASHFLOW
# -----------------------------
print("Loading fact_cashflow...")

cashflow_path = os.path.join(
    BASE_DIR,
    "..",
    "..",
    "data",
    "processed",
    "final_cashflow.csv"
)

cashflow = pd.read_csv(cashflow_path)

# REMOVE unwanted CSV id column
if "id" in cashflow.columns:
    cashflow = cashflow.drop(columns=["id"])

# RENAME symbol -> company_id if needed
if "symbol" in cashflow.columns:
    cashflow = cashflow.rename(columns={"symbol": "company_id"})

# REMOVE duplicate columns
cashflow = cashflow.loc[:, ~cashflow.columns.duplicated()]

print(cashflow.head())
print(cashflow.columns)

upsert(cashflow, "fact_cashflow", ["company_id", "year"])

print("fact_cashflow loaded successfully")
# -----------------------------
# LOAD FACT ANALYSIS
# -----------------------------
print("Loading fact_analysis...")

analysis_path = os.path.join(
    BASE_DIR,
    "..",
    "..",
    "data",
    "processed",
    "final_analysis.csv"
)

analysis = pd.read_csv(analysis_path)

# REMOVE unwanted CSV id column
if "id" in analysis.columns:
    analysis = analysis.drop(columns=["id"])

# RENAME symbol -> company_id if needed
if "symbol" in analysis.columns:
    analysis = analysis.rename(columns={"symbol": "company_id"})

# REMOVE duplicate columns
analysis = analysis.loc[:, ~analysis.columns.duplicated()]

print(analysis.head())
print(analysis.columns)

upsert(analysis, "fact_analysis", ["company_id"])

print("fact_analysis loaded successfully")
# -----------------------------
# LOAD FACT DOCUMENTS
# -----------------------------
print("Loading fact_documents...")

documents_path = os.path.join(
    BASE_DIR,
    "..",
    "..",
    "data",
    "processed",
    "final_documents.csv"
)

documents = pd.read_csv(documents_path)

# REMOVE unwanted CSV id column
if "id" in documents.columns:
    documents = documents.drop(columns=["id"])

# RENAME symbol -> company_id if needed
if "symbol" in documents.columns:
    documents = documents.rename(columns={"symbol": "company_id"})

# REMOVE duplicate columns
documents = documents.loc[:, ~documents.columns.duplicated()]

print(documents.head())
print(documents.columns)

upsert(documents, "fact_documents", ["company_id", "year"])

print("fact_documents loaded successfully")
# -----------------------------
# LOAD FACT PROS CONS
# -----------------------------
print("Loading fact_pros_cons...")

pros_cons_path = os.path.join(
    BASE_DIR,
    "..",
    "..",
    "data",
    "processed",
    "final_prosandcons.csv"
)

pros_cons = pd.read_csv(pros_cons_path)

# REMOVE unwanted CSV id column
if "id" in pros_cons.columns:
    pros_cons = pros_cons.drop(columns=["id"])

# RENAME symbol -> company_id if needed
if "symbol" in pros_cons.columns:
    pros_cons = pros_cons.rename(columns={"symbol": "company_id"})

# REMOVE duplicate columns
pros_cons = pros_cons.loc[:, ~pros_cons.columns.duplicated()]

print(pros_cons.head())
print(pros_cons.columns)

upsert(pros_cons, "fact_pros_cons", ["company_id"])

print("fact_pros_cons loaded successfully")