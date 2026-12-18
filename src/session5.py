import numpy as np, pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("data/transactions.csv").drop_duplicates()
df["hour_sin"] = np.sin(2 * np.pi * df["hour"] / 24)
df["hour_cos"] = np.cos(2 * np.pi * df["hour"] / 24)
features = ["amount", "hour_sin", "hour_cos", "is_new_device", "transactions_last_hour",
            "location_changed", "previous_failed_attempts"]  # transaction_id left out
X, y = df[features], df["is_fraud"]
print("X", X.shape, "y", y.shape)
print(X.isnull().sum())

preprocessor = Pipeline([("imputer", SimpleImputer(strategy="median")),
                         ("scaler", StandardScaler())])
Z = preprocessor.fit_transform(X)  # demo only; training fits on the training split
print("missing after:", np.isnan(Z).sum())
print("median used for amount:", round(preprocessor["imputer"].statistics_[0], 2))
print("means:", Z.mean(axis=0).round(2), "std:", Z.std(axis=0).round(2))
