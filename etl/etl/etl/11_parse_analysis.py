import pandas as pd

# Load analysis dataset
df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_analysis.csv"
)

# Function to extract percentage value
def extract_percentage(value):

    if pd.isnull(value):
        return None

    value = str(value)

    # Split by :
    if ":" in value:
        value = value.split(":")[-1]

    # Remove %
    value = value.replace("%", "").strip()

    try:
        return float(value)
    except:
        return None

# Create parsed columns
df["sales_growth_pct"] = df["compounded_sales_growth"].apply(extract_percentage)

df["profit_growth_pct"] = df["compounded_profit_growth"].apply(extract_percentage)

df["stock_cagr_pct"] = df["stock_price_cagr"].apply(extract_percentage)

df["roe_pct"] = df["roe"].apply(extract_percentage)

# Print sample output
print("\nPARSED ANALYSIS METRICS:\n")

print(
    df[
        [
            "company_id",
            "sales_growth_pct",
            "profit_growth_pct",
            "stock_cagr_pct",
            "roe_pct"
        ]
    ].head()
)

# Save processed dataset
df.to_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\processed\final_analysis.csv",
    index=False
)

print("\nAnalysis metrics parsed successfully!")