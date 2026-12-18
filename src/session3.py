import pandas as pd

df = pd.read_csv("data/transactions.csv")
print(df.head())
print(df.shape)
print(df.columns)
df.info()
print(df.isnull().sum())
print("duplicates:", df.duplicated().sum())
print(df["is_fraud"].value_counts())

clean = df.drop_duplicates()
print("after removing duplicates:", clean.shape)
print(clean["is_fraud"].value_counts())
print(clean["is_fraud"].value_counts(normalize=True) * 100)
