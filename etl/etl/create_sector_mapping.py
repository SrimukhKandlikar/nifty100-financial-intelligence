import pandas as pd

# =========================================
# LOAD COMPANIES CSV
# =========================================

df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_companies.csv"
)

# =========================================
# CLEAN COLUMN NAMES
# =========================================

df.columns = df.columns.str.strip().str.lower()

print("Columns found:")
print(df.columns)

# =========================================
# DETECT SYMBOL COLUMN
# =========================================

if "company_id" in df.columns:
    key_col = "company_id"

elif "symbol" in df.columns:
    key_col = "symbol"

elif "id" in df.columns:
    key_col = "id"

else:
    raise Exception("No symbol column found!")

# =========================================
# SECTOR MAPPING
# =========================================

sector_map = {

    # =====================
    # IT
    # =====================

    "TCS": "IT",
    "INFY": "IT",
    "WIPRO": "IT",
    "HCLTECH": "IT",
    "TECHM": "IT",
    "LTIM": "IT",
    "PERSISTENT": "IT",

    # =====================
    # BANKING
    # =====================

    "HDFCBANK": "Banking",
    "ICICIBANK": "Banking",
    "SBIN": "Banking",
    "AXISBANK": "Banking",
    "BANKBARODA": "Banking",
    "PNB": "Banking",
    "KOTAKBANK": "Banking",
    "INDUSINDBK": "Banking",
    "UNIONBANK": "Banking",

    # =====================
    # NBFC
    # =====================

    "BAJFINANCE": "NBFC",
    "BAJAJFINSV": "NBFC",
    "SHRIRAMFIN": "NBFC",
    "JIOFIN": "NBFC",
    "CHOLAFIN": "NBFC",

    # =====================
    # INSURANCE
    # =====================

    "SBILIFE": "Insurance",
    "HDFCLIFE": "Insurance",
    "ICICIPRULI": "Insurance",

    # =====================
    # OIL & GAS
    # =====================

    "BPCL": "Oil & Gas",
    "ONGC": "Oil & Gas",
    "IOC": "Oil & Gas",
    "RELIANCE": "Oil & Gas",
    "GAIL": "Oil & Gas",

    # =====================
    # ENERGY / POWER
    # =====================

    "ADANIGREEN": "Energy",
    "ADANIPOWER": "Power",
    "NTPC": "Power",
    "POWERGRID": "Power",
    "TATAPOWER": "Power",

    # =====================
    # FMCG
    # =====================

    "HINDUNILVR": "FMCG",
    "ITC": "FMCG",
    "NESTLEIND": "FMCG",
    "GODREJCP": "FMCG",
    "DABUR": "FMCG",
    "BRITANNIA": "FMCG",

    # =====================
    # AUTO
    # =====================

    "MARUTI": "Auto",
    "TATAMOTORS": "Auto",
    "M&M": "Auto",
    "BAJAJ-AUTO": "Auto",
    "EICHERMOT": "Auto",
    "HEROMOTOCO": "Auto",

    # =====================
    # PHARMA / HEALTHCARE
    # =====================

    "SUNPHARMA": "Pharma",
    "DRREDDY": "Pharma",
    "CIPLA": "Pharma",
    "DIVISLAB": "Pharma",
    "APOLLOHOSP": "Healthcare",

    # =====================
    # CEMENT
    # =====================

    "ULTRACEMCO": "Cement",
    "AMBUJACEM": "Cement",
    "SHREECEM": "Cement",

    # =====================
    # TELECOM
    # =====================

    "BHARTIARTL": "Telecom",

    # =====================
    # METALS
    # =====================

    "TATASTEEL": "Metals",
    "JSWSTEEL": "Metals",
    "HINDALCO": "Metals",
    "VEDL": "Metals",

    # =====================
    # DEFENCE
    # =====================

    "BEL": "Defence",
    "HAL": "Defence",

    # =====================
    # RETAIL
    # =====================

    "DMART": "Retail",
    "TRENT": "Retail",

    # =====================
    # HOLDING COMPANY
    # =====================

    "BAJAJHLDNG": "Holding Company"
}

# =========================================
# APPLY SECTOR MAPPING
# =========================================

df["sector"] = df[key_col].map(sector_map)

# Fill missing sectors
df["sector"] = df["sector"].fillna("Others")

# =========================================
# RENAME KEY COLUMN TO SYMBOL
# =========================================

df.rename(columns={key_col: "symbol"}, inplace=True)

# =========================================
# SAVE FILE
# =========================================

output_path = r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\sector_mapping.csv"

df[["symbol", "sector"]].to_csv(output_path, index=False)

# =========================================
# OUTPUT
# =========================================

print("\nsector_mapping.csv created successfully ✔")

print("\nSaved at:")
print(output_path)

print("\nPreview:")
print(df[["symbol", "sector"]].head())