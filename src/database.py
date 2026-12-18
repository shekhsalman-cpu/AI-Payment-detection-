import os, sqlite3

def connect():
    c = sqlite3.connect(os.getenv("FRAUD_DB", "fraud.db"))
    c.row_factory = sqlite3.Row
    c.executescript("""CREATE TABLE IF NOT EXISTS transactions(transaction_id TEXT PRIMARY KEY, payload TEXT,
      amount REAL, risk_score INT, risk_level TEXT, action TEXT, model_version TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS alerts(alert_id INTEGER PRIMARY KEY, transaction_id TEXT UNIQUE, risk_score INT,
      status TEXT DEFAULT 'OPEN', reason TEXT DEFAULT 'MODEL_SCORE_ABOVE_REVIEW_THRESHOLD');""")
    return c
