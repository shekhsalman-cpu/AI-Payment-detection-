"""Train Logistic Regression and Random Forest, compare them, save the selected model."""
import joblib, pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (average_precision_score, confusion_matrix, f1_score,
                             precision_score, recall_score)
from src.preprocess import FEATURES, add_time_features


def make_pipeline(classifier):
    return Pipeline([("imputer", SimpleImputer(strategy="median")),
                     ("scaler", StandardScaler()),
                     ("classifier", classifier)])


df = add_time_features(pd.read_csv("data/transactions.csv").drop_duplicates())
X, y = df[FEATURES], df["is_fraud"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y)

models = {
    "Logistic Regression": make_pipeline(LogisticRegression(max_iter=1000, class_weight="balanced")),
    "Random Forest": make_pipeline(RandomForestClassifier(
        n_estimators=200, class_weight="balanced", random_state=42, n_jobs=-1)),
}
scores = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    prob = model.predict_proba(X_test)[:, 1]
    pred = prob >= 0.5
    scores[name] = average_precision_score(y_test, prob)
    print(name, "precision", round(precision_score(y_test, pred, zero_division=0), 3),
          "recall", round(recall_score(y_test, pred), 3), "F1", round(f1_score(y_test, pred), 3),
          "AP", round(scores[name], 3), confusion_matrix(y_test, pred).tolist())

selected = max(scores, key=scores.get)
joblib.dump(models[selected], "models/fraud_model.joblib")
print("Selected:", selected)
