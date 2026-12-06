import sqlite3
import pandas as pd
conn = sqlite3.connect('/workspaces/tataplay_customer_retention_and_chatbot/data/tataplay.db')
df_subscribers_t = pd.read_csv("/workspaces/tataplay_customer_retention_and_chatbot/data/clean/subscribers.csv")
df_recharges_t = pd.read_csv("/workspaces/tataplay_customer_retention_and_chatbot/data/clean/recharges.csv")
df_plans_t = pd.read_csv("/workspaces/tataplay_customer_retention_and_chatbot/data/clean/plans.csv")
df_subscribers_t.to_sql("df_subscribers_t", conn, if_exists="replace")
df_recharges_t.to_sql("df_recharges_t", conn, if_exists="replace")
df_plans_t.to_sql("df_plans_t", conn, if_exists="replace")
conn.execute(
    """
    create table subscribers_table as
    select * from df_subscribers_t
    """)
conn.execute(
    """
    create table recharges_table as
    select * from df_recharges_t
    """)
conn.execute(
    """
    create table plans_table as
    select * from df_plans_t
    """)
conn.close()
