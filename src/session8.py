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
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, precision_score, recall_score, f1_score, confusion_matrix
rf_model = Pipeline([("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(n_estimators=200, class_weight="balanced", random_state=42, n_jobs=-1))])
rf_model.fit(X_train, y_train)
rf_predictions = rf_model.predict(X_test)
rf_probabilities = rf_model.predict_proba(X_test)[:, 1]
for name, p, pr in [("Logistic Regression", predictions, probabilities), ("Random Forest", rf_predictions, rf_probabilities)]:
    print(name, round(precision_score(y_test, p, zero_division=0), 3), round(recall_score(y_test, p), 3),
          round(f1_score(y_test, p), 3), round(average_precision_score(y_test, pr), 3),
          confusion_matrix(y_test, p).tolist())
import joblib
joblib.dump(model, "models/fraud_model.joblib")
