import pandas as pd

# Load cleaned CSV
df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_companies.csv"
)

# Remove leading/trailing spaces from company names
df["company_name"] = df["company_name"].str.strip()

# Fill missing website values
df["website"] = df["website"].fillna("Not Available")

# Fill missing logo values
df["company_logo"] = df["company_logo"].fillna("Not Available")

# Remove duplicate rows
df = df.drop_duplicates()

# Print missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING:\n")
print(df.isnull().sum())

# Save final cleaned companies file
df.to_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\processed\final_companies.csv",
    index=False
)

print("\nFinal cleaned companies dataset saved successfully!")