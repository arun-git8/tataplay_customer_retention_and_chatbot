import numpy as np
import pandas as pd
import matplotlib as plot
import re

df_subscribers = pd.read_csv("/workspaces/tataplay_customer_retention_and_chatbot/data/raw/subscribers.csv")
df_recharges = pd.read_csv("/workspaces/tataplay_customer_retention_and_chatbot/data/raw/recharges.csv")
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
for city in df_subscribers["city"]:
    city.strip()
    df_subscribers['city']=city

print(df_subscribers)

for city in df_subscribers["city"]:
    city.casefold()
    df_subscribers['city']=city

print(df_subscribers)

for city in df_subscribers["city"]:
    if(city == 'Bangalore'):
        city = 'Bengaluru'
    elif(city == 'Bombay'):
        city = 'Mumbai'
    elif(city == 'Madras'):
        city = 'Chennai'
    elif(city == 'Calcutta'):
        city= 'Kolkata'
    elif(city == 'New Delhi'):
        city = 'Delhi'
    elif(city == 'Hyd'):
        city = 'Hyderabad'
    else:
        city = 'Pune'

print(df_subscribers)


print("Drop coulmns closure_request_logged and next_cycle_recharge_inr subscribers file:")
df_subscribers = df_subscribers.drop(columns=["closure_request_logged","next_cycle_recharge_inr"])
print(df_subscribers)




print("************************************CLEAN RECHARGES***********************************")
