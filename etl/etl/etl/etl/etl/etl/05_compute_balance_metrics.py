import pandas as pd

# Load balancesheet data
df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_balancesheet.csv"
)

# Compute debt_to_equity ratio
df["debt_to_equity"] = (
    df["borrowings"] /
    (df["equity_capital"] + df["reserves"])
)

# Print sample output
print("\nBALANCE SHEET WITH DEBT TO EQUITY:\n")
print(
    df[
        [
            "company_id",
            "year",
            "borrowings",
            "equity_capital",
            "reserves",
            "debt_to_equity"
        ]
    ].head()
)

# Save processed file
df.to_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\processed\final_balancesheet.csv",
    index=False
)

print("\nDebt-to-equity metric added successfully!")