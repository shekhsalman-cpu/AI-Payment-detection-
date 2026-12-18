import time, requests
base = "http://127.0.0.1:8000"
print(requests.get(base + "/health").json(), "docs", requests.get(base + "/docs").status_code)
n = dict(transaction_id="TXN1001", amount=2500, hour=14, is_new_device=0,
         transactions_last_hour=1, location_changed=0, previous_failed_attempts=0)
cases = {"normal": n, "high amount": n | {"transaction_id": "TXN1002", "amount": 45000},
         "new device": n | {"transaction_id": "TXN1003", "is_new_device": 1},
         "invalid hour": n | {"transaction_id": "TXN1004", "hour": 25},
         "invalid amount": n | {"transaction_id": "TXN1005", "amount": -500}}
for name, body in cases.items():
    r = requests.post(base + "/predict", json=body)
    print(name, r.status_code, r.json() if r.ok else "rejected")
