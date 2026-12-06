Tata Play capstone project


--
Part A: Data Auditing, Cleaning & SQLite Database
When you start with raw CSV files, there are lots of little mistakes hiding inside. In Part A, I checked the raw data, fixed the messy parts, saved everything into a SQLite database (data/tataplay.db), and explored patterns using SQL.

What Problems I Found & Fixed
Duplicate rows — Removed repeated rows in subscribers and recharges.
Messy city names — Fixed old or short spellings like madras, bombay, hyd, and bangalore into proper city names.

Part B: Leak-Free Machine Learning & Cost Check
In Part B, I used the cleaned data to build machine learning models that predict churn fairly—without letting the model cheat by looking at post-cutoff or future information.

How I Kept It Fair ("No Peeking")
Cutoff date (2026-03-31): Only used information before April 1, 2026.
Dropped leaky columns: Removed columns like closure_request_logged and next_cycle_recharge_inr that could give away future/post-cutoff info.
Separate test set (20%): Split the data with random_state=42 so 20% (480 rows) stayed untouched until the final test check.
Clean pipelines: Fitted scalers, imputers, and encoders only on the training set so there is zero data leakage.

//Project Files & Folders
generate_data.py — Generates the raw CSV files in data/raw/ (kept untouched).
mock_llm.py and Bot/ — Support copilot helper and bot resources (kept untouched).
sql/queries.sql — SQL queries used to inspect churn and usage patterns (Part A).
requirements.txt — Python packages required for the project.




How to Run This Project
Open PowerShell inside this folder and run the steps in order:

//Reproduce:
Turn on your virtual environment and install libraries:
pip install -r requirements.txt 
