import numpy as np, pandas as pd
r = np.random.default_rng(42); n = 20000
hour = r.integers(0, 24, n)
df = pd.DataFrame({"transaction_id": [f"TXN{i:05d}" for i in range(n)],
 "amount": np.round(r.lognormal(7.3, 1.1, n), 2), "hour": hour,
 "is_new_device": r.binomial(1, .08, n), "transactions_last_hour": r.poisson(1.5, n),
 "location_changed": r.binomial(1, .07, n), "previous_failed_attempts": r.poisson(.2, n)})
z = (-6 + 1.6*df.is_new_device + 1.4*df.location_changed + .45*df.transactions_last_hour
     + .9*df.previous_failed_attempts + 1.1*(df.amount > 10000) + 1.0*(df.hour < 5))
df["is_fraud"] = r.binomial(1, 1/(1+np.exp(-z)))
df.loc[r.choice(n, 200, replace=False), "amount"] = np.nan
pd.concat([df, df.sample(50, random_state=1)]).to_csv("data/transactions.csv", index=False)
