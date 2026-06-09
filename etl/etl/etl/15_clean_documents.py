import pandas as pd

# Load documents dataset
df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_documents.csv"
)

# Fill missing annual report links
df["Annual_Report"] = df["Annual_Report"].fillna(
    "No Report Available"
)

# Remove duplicates
df = df.drop_duplicates()

# Print missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING:\n")
print(df.isnull().sum())

# Save processed dataset
df.to_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\processed\final_documents.csv",
    index=False
)

print("\nDocuments dataset cleaned successfully!")