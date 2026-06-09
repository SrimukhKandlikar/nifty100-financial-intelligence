import os

BASE_DIR = r"C:\Users\Dell\village_api\nifty100_financial_intelligence"

folders = [
    "data/raw",
    "data/clean",
    "data/processed",

    "etl/extract",
    "etl/transform",
    "etl/load",

    "sql/schema",
    "sql/constraints",
    "sql/views",

    "config",
    "logs"
]

print("Creating folder structure...\n")

for folder in folders:
    path = os.path.join(BASE_DIR, folder)
    os.makedirs(path, exist_ok=True)
    print("Created or exists:", path)

print("\n✅ Folder structure ready!")