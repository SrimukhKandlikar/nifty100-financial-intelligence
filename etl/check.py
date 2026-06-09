import pandas as pd

file_path = r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data\clean\sector_mapping.csv"

df = pd.read_csv(file_path)

print(df.head())
print(df.shape)
print(df.columns)