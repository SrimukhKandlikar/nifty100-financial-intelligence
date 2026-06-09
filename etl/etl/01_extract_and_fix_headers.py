import pandas as pd

# Read Excel file
df = pd.read_excel(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\raw\prosandcons.xlsx",
    engine="openpyxl"
)

# Set first row as header
df.columns = df.iloc[0]

# Remove first row
df = df[1:]

# Reset index
df = df.reset_index(drop=True)

# Print cleaned data
print("\nCLEANED DATA:\n")
print(df.head())

# Print fixed columns
print("\nFIXED COLUMN NAMES:\n")
print(df.columns)

# Save cleaned CSV
df.to_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_prosandcons.csv",
    index=False
)

print("\nClean CSV saved successfully!")