import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine
import urllib

SERVER = "onehubsqlserver003.database.windows.net"
DATABASE = "SourceSQLDB"
USERNAME = "AnkurBansal633"
PASSWORD = "AnkurBansal@633"    

connection_string = (
    "Driver={ODBC Driver 18 for SQL Server};"
    f"Server=tcp:{SERVER},1433;"
    f"Database={DATABASE};"
    f"Uid={USERNAME};"
    f"Pwd={PASSWORD};"
    "Encrypt=yes;"
    "TrustServerCertificate=no;"
    "Connection Timeout=30;"
)

params = urllib.parse.quote_plus(connection_string)

engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={params}",
    fast_executemany=True
)

BASE_PATH = Path(__file__).resolve().parent.parent / "data" / "sql"

TABLES = {
    "COSTLIST.csv": "COSTLIST",
    "INVOICE_LINE_ITEM.csv": "INVOICE_LINE_ITEM",
    "PRODUCING_STAT_RATIO_DETAIL.csv": "PRODUCING_STAT_RATIO_DETAIL"
}

for csv_file, table_name in TABLES.items():

    file_path = BASE_PATH / csv_file

    print(f"\nLoading {csv_file}...")

    df = pd.read_csv(file_path)

    print(f"Rows: {len(df)}")

    df.to_sql(
    name=table_name,
    con=engine,
    schema="dbo",
    if_exists="append",
    index=False,
    chunksize=1000
)

    print(f"Loaded into dbo.{table_name}")

print("\nAll files loaded successfully!")