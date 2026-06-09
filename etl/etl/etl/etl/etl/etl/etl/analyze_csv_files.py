import pandas as pd
import os

# Folder path
BASE_PATH = r"C:\Users\Dell\village_api\nifty100_financial_intelligence\data"

folders = ["clean", "processed"]

for folder in folders:
    folder_path = os.path.join(BASE_PATH, folder)

    print("\n" + "=" * 80)
    print(f"📂 ANALYZING FOLDER: {folder.upper()}")
    print("=" * 80)

    for file in os.listdir(folder_path):

        if file.endswith(".csv"):

            file_path = os.path.join(folder_path, file)

            print("\n" + "-" * 80)
            print(f"📄 FILE: {file}")
            print("-" * 80)

            try:
                df = pd.read_csv(file_path)

                # Basic info
                print(f"\n✅ Shape: {df.shape}")

                # Column names
                print("\n📌 Columns:")
                for col in df.columns:
                    print(f"   - {col}")

                # Data types
                print("\n📊 Data Types:")
                print(df.dtypes)

                # Missing values
                print("\n⚠ Missing Values:")
                print(df.isnull().sum())

                # Sample rows
                print("\n🧾 First 3 Rows:")
                print(df.head(3))

            except Exception as e:
                print(f"\n❌ Error reading {file}:")
                print(e)

print("\n🚀 ANALYSIS COMPLETE")