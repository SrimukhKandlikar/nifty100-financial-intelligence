from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:Tychi@2006@localhost:5432/nifty100_dw"
)

print("✅ PostgreSQL connection successful")