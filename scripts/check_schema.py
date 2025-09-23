import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL"))

with engine.connect() as c:
    r1 = c.execute(text("select schema_name from information_schema.schemata where schema_name='traffic'")).fetchall()
    r2 = c.execute(text("select table_schema, table_name from information_schema.tables where table_schema='traffic' order by 2")).fetchall()
    r3 = c.execute(text("select schemaname, matviewname from pg_matviews where schemaname='traffic'")).fetchall()
    print("Schema traffic:", r1)
    print("Tables/views:", r2)
    print("Materialized views:", r3)
