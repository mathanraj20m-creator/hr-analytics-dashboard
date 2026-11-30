import pandas as pd

# Read CSV file
df = pd.read_csv("Data/WA_Fn-UseC_-HR-Employee-Attrition.csv")

print(df.head())

print(df.info())

print(df.isnull().sum())

df = df.drop_duplicates()

df.to_csv("Data/clean_HR-Employee-Attrition.csv", index=False)

print("Data cleaned successfully!")