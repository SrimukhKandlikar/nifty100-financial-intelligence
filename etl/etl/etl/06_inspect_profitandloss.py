import pandas as pd

# Load profit and loss dataset
df = pd.read_csv(
    r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\clean_profitandloss.csv"
)

# Show first 5 rows
print("\nFIRST 5 ROWS:\n")
print(df.head())

# Show column names
print("\nCOLUMN NAMES:\n")
print(df.columns)

# Show data types
print("\nDATA TYPES:\n")
print(df.dtypes)

# Show missing values
print("\nMISSING VALUES:\n")
print(df.isnull().sum())

# Show shape
print("\nSHAPE OF DATA:\n")
print(df.shape)