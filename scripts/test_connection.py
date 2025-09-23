import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Läs in .env
load_dotenv()

# Hämta connection string
db_url = os.getenv("DATABASE_URL")

if not db_url:
    raise ValueError("Ingen DATABASE_URL hittades i .env!")

# Skapa engine
engine = create_engine(db_url)

# Testa anslutning genom att köra en enkel query
with engine.connect() as conn:
    result = conn.execute(text("SELECT version();"))
    print("Connected! PostgreSQL version:", result.scalar())
