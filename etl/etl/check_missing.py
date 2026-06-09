import pandas as pd

companies = pd.read_csv("C:/Users/Dell/village_api/nifty100_financial_intelligence/etl/data/dim_company.csv")

balance = pd.read_csv("C:/Users/Dell/village_api/nifty100_financial_intelligence/etl/data/fact_balance_sheet.csv")

missing = set(balance["company_id"]) - set(companies["id"])

print("Missing IDs:")
print(missing)

print("\nCount:")
print(len(missing))