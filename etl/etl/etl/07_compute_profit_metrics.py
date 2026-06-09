import pandas as pd

# Load profit and loss dataset
df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_profitandloss.csv"
)

# Compute net profit margin
df["net_profit_margin_pct"] = (
    df["net_profit"] / df["sales"]
) * 100

# Compute expense ratio
df["expense_ratio_pct"] = (
    df["expenses"] / df["sales"]
) * 100

# Print sample output
print("\nPROFITABILITY METRICS:\n")

print(
    df[
        [
            "company_id",
            "year",
            "sales",
            "expenses",
            "net_profit",
            "net_profit_margin_pct",
            "expense_ratio_pct"
        ]
    ].head()
)

# Save processed file
df.to_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\processed\final_profitandloss.csv",
    index=False
)

print("\nProfitability metrics added successfully!")