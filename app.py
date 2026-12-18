import pandas as pd, requests, streamlit as st
from src.database import connect

st.title("Payment Fraud Detection Dashboard")
top = st.container()
with st.form("tx"):
    d = {"transaction_id": st.text_input("Transaction ID", "TXN1001"),
         "amount": st.number_input("Amount (₹)", 1.0, value=500.0),
         "hour": st.number_input("Hour", 0, 23, 14),
         "is_new_device": int(st.checkbox("New device")),
         "location_changed": int(st.checkbox("Unusual location")),
         "transactions_last_hour": st.number_input("Transactions in last hour", 0, value=1),
         "previous_failed_attempts": st.number_input("Previous failed attempts", 0, value=0)}
    if st.form_submit_button("Analyze Transaction"):
        try:
            r = requests.post("http://127.0.0.1:8000/predict", json=d, timeout=10)
            r.raise_for_status()
            x = r.json()
            st.success(f"Score {x['risk_score']}/100 | {x['risk_level']} | {x['action']}")
        except requests.RequestException as e:
            st.error(f"API error: {e}")
db = connect()
tx = pd.read_sql("SELECT transaction_id,amount,risk_score,action,created_at FROM transactions ORDER BY created_at DESC", db)
al = pd.read_sql("SELECT * FROM alerts WHERE status='OPEN'", db)
a, b, c = top.columns(3)
a.metric("Processed", len(tx)); b.metric("High risk", int((tx.risk_score >= 70).sum())); c.metric("Open alerts", len(al))
st.subheader("Transaction history"); st.dataframe(tx)
st.subheader("Open alerts"); st.dataframe(al)
