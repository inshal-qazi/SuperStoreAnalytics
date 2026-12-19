
import duckdb
from pathlib import Path

# Project root directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# CSV location
DATA_PATH = PROJECT_DIR / "data" / "Final_file.csv"

# Check CSV
if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

# Create DuckDB connection
connection = duckdb.connect(database=":memory:")

# Escape single quotes in the file path
csv_path = str(DATA_PATH).replace("'", "''")

# Create a view from CSV
connection.execute(f"""
    CREATE VIEW superstore AS
    SELECT *
    FROM read_csv_auto('{csv_path}')
""")


def run_query(sql):
    return connection.execute(sql).fetchdf()
