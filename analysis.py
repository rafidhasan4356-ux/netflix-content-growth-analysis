import pandas as pd

import numpy as np

df = pd.read_csv(r"A:\Netflix Data set\archive\netflix_titles.csv")

df_info = df.info(memory_usage="deep")

print(df.head(5))

print("Printing Missing Values")

print(df.isnull().sum())

# Filling missing Values 

df["director"] = df["director"].fillna("Unknown")

# print(df["director"].isnull().sum())

# print(df["cast"].head(20))

df["cast"] = df["cast"].fillna("Unknown")

# print(df["cast"].isnull().sum())

# print(df["country"].head())

df["country"]= df["country"].fillna("Unknown")

# print(df["country"].isnull().sum())

# print(df["date_added"].head())

df["date_added"] = df["date_added"].fillna("Unknown")

# print(df["date_added"].isnull().sum())

# print(df["rating"].head())

df["rating"] = df["rating"].fillna("Unknown")

# print(df["rating"].isnull().sum())

# print(df["duration"].head())

df["duration"] = df["duration"].fillna("Unknown")

# print(df["duration"].isnull().sum())

df["date_added_dt"]= pd.to_datetime(df["date_added"],errors="coerce")

# print(df["release_year"].head())

# Extracting date and month 

df["year_added"] = df["date_added_dt"].dt.year

df["month_added"] = df["date_added_dt"].dt.month

# split the string into list 

df["genere_list"] = df["listed_in"].str.split(", ")

# Explode the list so each genere has its own row 

df_generes = df.explode("genere_list")

# now count each genere 

genere_counts = df_generes["genere_list"].value_counts()

print(genere_counts)

year_type_counts = df.groupby(["year_added","type"]).size().reset_index(name="count")

print(year_type_counts)

genere_count_yearly = df_generes.groupby(["year_added","genere_list"]).size().reset_index(name="count")

print(genere_count_yearly)

# Rolling Average 

genere_count_yearly = genere_count_yearly.sort_values(["genere_list","year_added"])

print(genere_count_yearly)

genere_count_yearly["rolling average"] = genere_count_yearly.groupby("genere_list")["count"].transform(
    lambda x : x.rolling(window=3,min_periods=1).mean()
)

print(genere_count_yearly["rolling average"])

# statistical check

# groupby genere count and compute std of count across years 

genere_volatility = genere_count_yearly.groupby("genere_list")['count'].std().reset_index(name='std_dev')


# sort to see volatile generies first 

genere_volatility = genere_volatility.sort_values('std_dev', ascending=False)

print(genere_volatility)
