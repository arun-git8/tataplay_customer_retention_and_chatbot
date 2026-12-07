import sqlite3

conn = sqlite3.connect("data/tataplay.db")
cursor = conn.cursor()

print("Check row counts inside the database:")
cursor = conn.cursor()
for table_name in ["subscribers_table", "recharges_table", "plans_table"]:
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cursor.fetchone()[0]
    print(f"Table '{table_name}' row count:", count)

print("Check coulmns inside the database:")    
for table in ["subscribers_table", "recharges_table", "plans_table"]:
    cursor.execute(f"PRAGMA table_info({table})")
    cols = [row[1] for row in cursor.fetchall()]
    print(f"{table} columns:", cols)

conn.close()
