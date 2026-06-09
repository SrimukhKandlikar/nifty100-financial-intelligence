from sqlalchemy import create_engine, text

# =========================
# CONNECTION
# =========================
engine = create_engine(
    "postgresql+psycopg2://postgres:Tychi%402006@localhost:5432/bluestock_dw"
)

print("PostgreSQL connection successful!")

# =========================
# DROP ONLY ML TABLES
# =========================
tables_to_drop = [
    "fact_ml_scores",
    "fact_pros_cons"
]

with engine.connect() as conn:
    for table in tables_to_drop:
        try:
            conn.execute(text(f"DROP TABLE IF EXISTS {table} CASCADE"))
            print(f"{table} dropped ✔")
        except Exception as e:
            print(f"Error dropping {table}: {e}")

print("ML tables reset completed ✔")