Tata Play customer rentention and chatbot creation capstone project


--
Part A: Data Cleaning & SQLite Database

In Part A, checked the raw data, cleaned up the raw data, saved everything into a SQLite database (data/tataplay.db), and explored patterns using SQL.

Problems found and fixed:
Duplicate rows : Removed repeated rows in subscribers and recharges.
Messy city names : Fixed old or short spellings like madras, bombay, hyd, and bangalore into proper city names.
standardize : city and amount_inr, amount_inr to monthly_recharge_inr
Parse : parse recharge_date to date
Finally subscribers and recharges are cleaned up and saved as per requiremnts. plans were copied as it is as per requirement.


Part B: Leak-Free Machine Learning & Cost Check
In Part B, used the cleaned data to build machine learning models that predict churn fairly—without letting the model cheat by looking at post-cutoff or future information.

Cutoff date (2026-03-31): Only used information before April 1, 2026.
Dropped leaky columns: Removed columns like closure_request_logged and next_cycle_recharge_inr that could give away future/post-cutoff info.
Separate test set (20%): Split the data with random_state=42 so 20% (480 rows) stayed untouched until the final test check.
Clean pipelines: Fitted scalers, imputers, and encoders only on the training set so there is zero data leakage.

//Project Files & Folders
generate_data.py - Generates the raw CSV files in data/raw/ (kept untouched).
mock_llm.py - Support copilot helper and bot resources (kept untouched).
data_cleanup.py - cleansup raw data from subscribers and recharges (Part A)
write_clean_tables_to_sql_db.py - write cleaneed tables to data/tataplay.db(Part A)
check_row_coulmns_in_dataplay_db.py - cheks row count and columns in tataplay.db (Part A)
sql/queries.sql - SQL queries used to inspect churn and usage patterns (Part A).
write_clean_tables_to_sql_db.py - write cleaneed tables to data/tataplay.db(Part A)
run_sql_queries.py - to run sql queris Q1 to Q4 (Part A)
model_build_featues.py - selected featues for model build and stored in data/processed/modeling_features.csv (Part B)
train_test_split.py - splitted cleaned data for training and test and stored in data/splits/ and test_scores.csv in outputs/ (Part B)
tune_threshold.py - tune with cross validation and alert threshold (Part B)
train_models.py - trained all 3 selected models and stored results in models/ (Part B)
test_evaluation.py - prints best model out of 3 models based on evaluation metrics and stores churn_model.joblib to outputs (Part B)
revenue_risk.py - calculate revenue at risk and stores the priority data to data/processed/ (Part C)
policy_arg_helper.py - policy handler (Part D)
llm_client - llm client based on open ai model (Part D)
tata_copiolt_support.py - copiolt support (Part D) 
ticket_solver.py - ticket organizer (Part D)
requirements.txt - Python packages required for the project.




How to Run This Project

//Reproduce:
Turn on your virtual environment and install libraries:
source .venv/bin/activate
pip install -r requirements.txt 
