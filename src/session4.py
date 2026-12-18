import pandas as pd, matplotlib.pyplot as plt, seaborn as sns

df = pd.read_csv("data/transactions.csv").drop_duplicates()
print(df.groupby("is_fraud")["amount"].agg(["count", "mean", "median", "min", "max"]).round(2))

df["is_fraud"].value_counts().plot(kind="bar")
plt.title("Fraud vs Genuine Transactions")
plt.xlabel("Fraud Label")
plt.ylabel("Number of Transactions")
plt.tight_layout(); plt.savefig("charts/1_distribution.png"); plt.show(); plt.close()

sns.histplot(data=df, x="hour", hue="is_fraud", bins=24)
plt.title("Transactions by Hour")
plt.tight_layout(); plt.savefig("charts/2_hour.png"); plt.show(); plt.close()

sns.boxplot(data=df, x="is_fraud", y="amount")
plt.title("Transaction Amount by Fraud Label")
plt.tight_layout(); plt.savefig("charts/3_amount.png"); plt.show(); plt.close()

night = df.hour < 5
print("fraud rate 0-4h:", round(df[night].is_fraud.mean()*100, 2), "other:", round(df[~night].is_fraud.mean()*100, 2))
