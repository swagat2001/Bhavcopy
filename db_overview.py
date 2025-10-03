import sqlite3

db_path = r'C:\Users\Admin\Desktop\Bhavcopy\nse_cash.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 1. List all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [row[0] for row in cursor.fetchall()]
print("Tables found:", tables)

for table in tables:
    print(f"\n--- Table: {table} ---")
    # 2. Count rows
    cursor.execute(f"SELECT COUNT(*) FROM {table};")
    count = cursor.fetchone()[0]
    print(f"Total rows: {count}")

    # 3. Print first 10 rows
    cursor.execute(f"SELECT * FROM {table} LIMIT 10;")
    rows = cursor.fetchall()
    print("First 10 rows:")
    for row in rows:
        print(row)

conn.close()