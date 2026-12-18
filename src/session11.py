import requests
from src.database import connect
url = "http://127.0.0.1:8000/predict"
low = dict(transaction_id="TXN001", amount=500, hour=14, is_new_device=0,
           transactions_last_hour=1, location_changed=0, previous_failed_attempts=0)
high = dict(low, transaction_id="TXN003", amount=45000, hour=2, is_new_device=1,
            transactions_last_hour=15, location_changed=1, previous_failed_attempts=3)
for name, body in [("low", low), ("high", high), ("same again", high), ("same ID, new amount", high | {"amount": 10})]:
    r = requests.post(url, json=body); print(name, r.status_code, r.json())
db = connect()
for table in ("transactions", "alerts"):
    print(table.upper())
    for row in db.execute(f"SELECT * FROM {table}"):
        print({k: row[k] for k in row.keys() if k != "payload"})
