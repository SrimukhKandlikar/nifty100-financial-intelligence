import pandas as pd

# Load dataset
df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_prosandcons.csv"
)

# Fill missing pros
df["pros"] = df["pros"].fillna("No pros available")

# Fill missing cons
df["cons"] = df["cons"].fillna("No cons available")

# Remove duplicates
df = df.drop_duplicates()

# Print missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING:\n")
print(df.isnull().sum())

# Save processed dataset
df.to_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\processed\final_prosandcons.csv",
    index=False
)

print("\nPros and cons dataset cleaned successfully!")