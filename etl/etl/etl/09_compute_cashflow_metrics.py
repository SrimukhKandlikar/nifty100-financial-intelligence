import pandas as pd

# Load cashflow dataset
df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_cashflow.csv"
)

# Compute free cash flow
df["free_cash_flow"] = (
    df["operating_activity"] +
    df["investing_activity"]
)

# Print sample output
print("\nFREE CASH FLOW METRICS:\n")

print(
    df[
        [
            "company_id",
            "year",
            "operating_activity",
            "investing_activity",
            "free_cash_flow"
        ]
    ].head()
)

# Save processed dataset
df.to_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\processed\final_cashflow.csv",
    index=False
)

print("\nFree cash flow metric added successfully!")