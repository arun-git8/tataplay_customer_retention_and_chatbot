import numpy as np
import pandas as pd
import pandas.compat as pdcompat
from io import StringIO
import matplotlib as plot
import re
import requests
import sqlite3
import json
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import *
from sklearn.linear_model import Ridge
from sklearn.linear_model import Lasso
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder

df_subscribers = pd.read_csv("/workspaces/tataplay_customer_retention_and_chatbot/data/raw/subscribers.csv")
df_recharges = pd.read_csv("/workspaces/tataplay_customer_retention_and_chatbot/data/raw/recharges.csv")
df_plans = pd.read_csv("/workspaces/tataplay_customer_retention_and_chatbot/data/raw/plans.csv")

print("************************************AUDIT RAW TABLES***********************************")

print("***************************AUDIT SUBSCRIBERS RAW TABLE******************************")

print("Dimensions of subscribers table:")
print(df_subscribers.shape)
print("Datatypes of coulmns in subscribers table:")
print(df_subscribers.dtypes)
print("Subscribers data:missing values count per coulmn:")
print(df_subscribers.isnull().sum())
print("Subscribers data:missing values count per coulmn percentage:")
print((df_subscribers.isnull().mean()*100).round(2))
print("Subscribers data:no of rows:")
print(len(df_subscribers))
print("Subscribers data:no of duplicate rows:")
print(df_subscribers.duplicated().sum())
print("Subscribers data:no of distinct subscriber ids:")
print(df_subscribers['subscriber_id'].nunique())
print("Subscribers data:age coulmn blank count:")
print(df_subscribers["age"].isnull().sum())
print("Subscribers data:value count for age range 10 to 100:")
print(df_subscribers["age"].between(10,100).sum())
print("Subscribers data:payment_mode coulmn blank count:")
print(df_subscribers["payment_mode"].isnull().sum())
print("Subscribers data:no of distinct city spellings:")
print(df_subscribers['city'].nunique())
print("Subscribers data:no of distinct auto_renew spellings:")
print(df_subscribers['auto_renew'].nunique())
print("Subscribers data:next_cycle_recharge_inr coulmn blank count:")
print(df_subscribers["next_cycle_recharge_inr"].isnull().sum())


print("Statistics of subscribers data:")
print(df_subscribers.describe())

print("***************************AUDIT RECHARGES RAW TABLE******************************")

print("Dimensions of recharges table:")
print(df_recharges.shape)
print("Datatypes of coulmns in recharges table:")
print(df_recharges.dtypes)
print("Recharges data:missing values count per coulmn:")
print(df_recharges.isnull().sum())
print("Recharges data:missing values count per coulmn percentage:")
print((df_recharges.isnull().mean()*100).round(2))
print("Recharges data:no of rows:")
print(len(df_recharges))
print("Recharges data:no of duplicate rows:")
print(df_recharges.duplicated().sum())
print("Recharges data:no of distinct recharge ids:")
print(df_recharges['recharge_id'].nunique())
print("Recharges data:amount_inr coulmn values count that are not plain numbers:")
if(df_recharges["amount_inr"].dtype=='str'):
  df_recharges = df_recharges
  print(len(df_recharges))
print("Recharges data:no of distinct raw status spellings:")
print(df_recharges['status'].nunique())
print("Recharges data:value count for subscriber_id didnt match subscribers.csv file:")
print(len(df_recharges)-len(df_recharges[df_recharges["subscriber_id"].isin(df_subscribers["subscriber_id"])]))


print("************************************CLEAN SUBSCRIBERS***********************************")

duplicates = df_subscribers[df_subscribers.duplicated()]
print(duplicates)
print("Remove Duplicate rows in subscribers file:")
df_subscribers = df_subscribers.drop_duplicates()
print(df_subscribers)
print("Trim spaces, ignore case and Map city name to other names in subscribers file:")

df_city = df_subscribers['city'].unique()
print(df_city)

df_subscribers['city']=df_subscribers['city'].str.lower()
print(df_subscribers)

df_subscribers.loc[df_subscribers['city']=="bangalore","city"]="bengaluru"
df_subscribers.loc[df_subscribers['city']=="bombay","city"]="mumbai"
df_subscribers.loc[df_subscribers['city']=="calcutta","city"]="kolkata"
df_subscribers.loc[df_subscribers['city']=="madras","city"]="chennai"
df_subscribers.loc[df_subscribers['city']=="new delhi","city"]="delhi"
df_subscribers.loc[df_subscribers['city']=="hyd","city"]="hyderabad"
print(df_subscribers)

df_subscribers['city']=df_subscribers['city'].str.strip()

df_city_un = df_subscribers['city'].unique()
print(df_city_un)

print("Standardize cities names as per requiremnt:")
df_subscribers.loc[df_subscribers['city']=="bengaluru","city"]="Bengaluru"
df_subscribers.loc[df_subscribers['city']=="mumbai","city"]="Mumbai"
df_subscribers.loc[df_subscribers['city']=="kolkata","city"]="Kolkata"
df_subscribers.loc[df_subscribers['city']=="chennai","city"]="Chennai"
df_subscribers.loc[df_subscribers['city']=="delhi","city"]="Delhi"
df_subscribers.loc[df_subscribers['city']=="hyderabad","city"]="Hyderabad"
print(df_subscribers)

print("Standardize auto_renew to Yes/No:")
df_subscribers.loc[df_subscribers['auto_renew']==1,"auto_renew"]="Yes"
df_subscribers.loc[df_subscribers['auto_renew']==0,"auto_renew"]="No"
df_subscribers.loc[df_subscribers['auto_renew']=="Y","auto_renew"]="Yes"
df_subscribers.loc[df_subscribers['auto_renew']=="N","auto_renew"]="No"
df_subscribers.loc[df_subscribers['auto_renew']=="yes","auto_renew"]="Yes"
df_subscribers.loc[df_subscribers['auto_renew']=="no","auto_renew"]="No"
print(df_subscribers['auto_renew'])

df_auto_renew_un = df_subscribers['auto_renew'].unique()
print(df_auto_renew_un)

print("Subscribers data:age outside 10 to 100 should have missing value:")
df_subscribers.loc[df_subscribers['age']>=100.01,"age"]=np.nan
df_subscribers.loc[df_subscribers['age']<=9.99,"age"]=np.nan
print(df_subscribers["age"])

print("Subscribers data:City wise count :")
print(df_subscribers["city"].value_counts())

print("Subscribers data:auto_renew value count :")
print(df_subscribers["auto_renew"].value_counts())

print("Subscribers data:age missing value count :")
print(df_subscribers["age"].isna().sum())

print("Subscribers data:payment_mode missing value count :")
print(df_subscribers["payment_mode"].isna().sum())

print("Subscribers data:remaining churned customers count and percentage :")
df_subscribers_churned = df_subscribers[df_subscribers['churned']==1]
churned_customers_count = df_subscribers_churned["churned"].value_counts()
print("churned_cusomers count:")
print(churned_customers_count)
churned_customers_per = df_subscribers["churned"].value_counts(normalize=True).mul(100).round(1).astype(str) + '%'
print("churned_cusomers percentage:")
print(churned_customers_per[1])

print("Dropping 2 coulmns that are not used from subscribers:")
print("Drop coulmns closure_request_logged and next_cycle_recharge_inr subscribers file:")
df_subscribers = df_subscribers.drop(columns=["closure_request_logged","next_cycle_recharge_inr"])
print(df_subscribers)




print("************************************CLEAN RECHARGES***********************************")
print("no of rown in recharges table original:")
print(len(df_recharges))
print("Recharges table no of duplicate rows:")
print(df_recharges.duplicated().sum())
print("Remove duplicate rows and remove rows whose subscriber doesnt exist")
df_recharges.drop_duplicates(keep='first',inplace=True)
df_recharges.drop(df_recharges[~df_recharges["subscriber_id"].isin(df_subscribers["subscriber_id"])].index,inplace=True)
print("no of rown in recharges table after duplicates and doesnt exist subscribers removal:")
print(len(df_recharges))
df_recharges['status'] = df_recharges['status'].str.lower()
print(df_recharges['status'])

df_recharges["amount_inr"] = df_recharges["amount_inr"].replace("INR ","")
print(df_recharges["amount_inr"])
df_recharges["amount_inr"]= pd.to_numeric(df_recharges["amount_inr"],errors='coerce')
print(df_recharges["amount_inr"])
df_recharges["amount_inr"] = df_recharges["amount_inr"].astype('Int64')
print(df_recharges["amount_inr"])
df_recharges=df_recharges.rename(columns={"amount_inr":"monthly_recharge_inr"})
print(df_recharges)
print(df_recharges["recharge_date"])
df_recharges['recharge_date'] = pd.to_datetime(df_recharges['recharge_date'], format='%Y-%m-%d')
print(df_recharges["recharge_date"])
print("rebuild amounts count:")
print(df_recharges["monthly_recharge_inr"].value_counts().sum())
print("recharge status value counts:")
print(df_recharges["status"].value_counts())
print("Total sucessfull recharge amount:")
print(df_recharges.loc[df_recharges['status'] == 'success','monthly_recharge_inr'].sum())


print(df_recharges)

print("************************************CLEAN PLANS***********************************")

print(df_plans)
