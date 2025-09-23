import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL"))

def run_sql(path):
    with open(path, "r", encoding="utf-8") as f:
        sql = f.read()
    with engine.begin() as conn:
        # Split on semicolon and process each statement
        statements = [s.strip() for s in sql.split(";") if s.strip()]
        for statement in statements:
            # Remove comments but keep the SQL
            lines = statement.split('\n')
            clean_lines = []
            for line in lines:
                if '--' in line:
                    # Keep only the part before the comment
                    clean_lines.append(line.split('--')[0].strip())
                else:
                    clean_lines.append(line.strip())
            clean_statement = ' '.join(clean_lines).strip()
            if clean_statement:
                print(f"  Executing: {clean_statement[:50]}...")
                conn.execute(text(clean_statement))

if __name__ == "__main__":
    # Kör SQL-filer i rätt ordning
    sql_files = [
        "../sql/01_schema.sql",
        "../sql/02_tables.sql", 
        "../sql/03_indexes.sql",
        "../sql/04_views.sql"
    ]
    
    for sql_file in sql_files:
        print(f"Running {sql_file}...")
        run_sql(sql_file)
    
    print("Applied all schema, tables, indexes & views ✔")
