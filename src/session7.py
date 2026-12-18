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
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
model = Pipeline([("preprocessor", preprocessor),
                  ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))])
model.fit(X_train, y_train)
predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)[:, 1]
print("train", X_train.shape, "test", X_test.shape, "fraud", y_train.sum(), y_test.sum())
print(predictions[:10])
print(probabilities[:10].round(3))
print("predicted fraud:", predictions.sum())
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
print("Accuracy:", accuracy_score(y_test, predictions))
print("Precision:", precision_score(y_test, predictions, zero_division=0))
print("Recall:", recall_score(y_test, predictions, zero_division=0))
print("F1:", f1_score(y_test, predictions, zero_division=0))
print(confusion_matrix(y_test, predictions))

ts = np.arange(0.1, 0.91, 0.1)
rows = [confusion_matrix(y_test, probabilities >= t).ravel() for t in ts]
for t, (tn, fp, fn, tp) in zip(ts, rows):
    print(f"t={t:.1f} TP={tp} FP={fp} TN={tn} FN={fn}")
fig, (a, b) = plt.subplots(2, 1, figsize=(6, 7), sharex=True)
a.plot(ts, [r[3] for r in rows], marker="o", label="True positives")
a.plot(ts, [r[2] for r in rows], marker="o", label="False negatives")
b.plot(ts, [r[1] for r in rows], marker="o", label="False positives")
b.plot(ts, [r[0] for r in rows], marker="o", label="True negatives")
a.set_title("Effect of threshold"); a.legend(); b.legend(); b.set_xlabel("Threshold")
plt.tight_layout(); plt.savefig("charts/4_threshold.png")
