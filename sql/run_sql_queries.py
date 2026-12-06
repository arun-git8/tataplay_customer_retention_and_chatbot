import sqlite3
import pandas as pd

conn = sqlite3.connect("/workspaces/tataplay_customer_retention_and_chatbot/data/tataplay.db")

with open("/workspaces/tataplay_customer_retention_and_chatbot/sql/queries.sql", "r", encoding="utf-8") as f:
    sql_text = f.read()

queries = [q.strip() for q in sql_text.split(";") if q.strip()]

for i, query in enumerate(queries, start=1):
    print(f"\n=== Query {i} Result ===")
    result_df = pd.read_sql_query(query, conn)
    print(result_df.to_string(index=False))

conn.close()
