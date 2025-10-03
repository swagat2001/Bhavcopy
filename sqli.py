import sqlite3
import pandas as pd

db_path = r'C:\Users\Admin\Desktop\Bhavcopy\nse_cash.db'
conn = sqlite3.connect(db_path)

# Get all table names
tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)['name'].tolist()

# Create a Pandas Excel writer
excel_path = r'C:\Users\Admin\Desktop\Bhavcopy\nse_cash_tables.xlsx'
with pd.ExcelWriter(excel_path) as writer:
    for table in tables:
        df = pd.read_sql(f"SELECT * FROM {table}", conn)
        df.to_excel(writer, sheet_name=table, index=False)

conn.close()
print(f"All tables exported to {excel_path}")