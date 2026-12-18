import numpy as np
FEATURES = ["amount", "hour_sin", "hour_cos", "is_new_device", "transactions_last_hour",
            "location_changed", "previous_failed_attempts"]

def add_time_features(df):
    df = df.copy()
    df["hour_sin"] = np.sin(2*np.pi*df["hour"]/24)
    df["hour_cos"] = np.cos(2*np.pi*df["hour"]/24)
    return df
