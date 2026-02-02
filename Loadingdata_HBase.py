import json
import os
import happybase
from datetime import datetime
from collections import defaultdict

# ---------------- CONFIG ----------------
DATA_FOLDER = r"C:\Bigdata_analytics_project\data"
HBASE_HOST = 'localhost'
THRIFT_PORT = 9090

USER_TABLE = 'user_sessions'
PRODUCT_TABLE = 'product_metrics'

SESSION_FILES = ["sessions_0.json", "sessions_1.json"]
TRANSACTIONS_FILE = os.path.join(DATA_FOLDER, "transactions_subset.json")

BATCH_SIZE = 1000  # Number of rows per batch

# ---------------- CONNECT ----------------
connection = happybase.Connection(HBASE_HOST, port=THRIFT_PORT)
connection.open()

user_table = connection.table(USER_TABLE)
product_table = connection.table(PRODUCT_TABLE)

# ---------------- LOAD USER SESSIONS ----------------
print("Loading sessions into user_sessions table...")
product_daily_metrics = defaultdict(lambda: defaultdict(lambda: {'views': 0, 'clicks': 0, 'sales': 0, 'revenue': 0.0}))

for file_name in SESSION_FILES:
    file_path = os.path.join(DATA_FOLDER, file_name)
    print(f"Processing sessions: {file_path}...")
    
    with open(file_path, 'r') as f:
        sessions = json.load(f)
    
    with user_table.batch(batch_size=BATCH_SIZE) as batch:
        for session in sessions:
            # ---- Row key: user_id + reverse timestamp ----
            ts = int(datetime.strptime(session['start_time'], "%Y-%m-%dT%H:%M:%S").timestamp() * 1000)
            reverse_ts = 9999999999999 - ts
            row_key = f"{session['user_id']}#{reverse_ts}"

            # ---- session column family ----
            row_data = {
                'session:session_id': session['session_id'],
                'session:start_time': session['start_time'],
                'session:end_time': session['end_time'],
                'session:device': session.get('device_profile', {}).get('type', ''),
                'session:referrer': session.get('referrer', '')
            }

            # ---- activity column family ----
            for p in session.get('viewed_products', []):
                row_data[f"activity:viewed:{p}"] = session['start_time']
                date = session['start_time'].split("T")[0]
                product_daily_metrics[p][date]['views'] += 1

            for c in session.get('cart_contents', []):
                # Handle both dict and string formats
                if isinstance(c, dict):
                    pid = c.get('product_id')
                    qty = c.get('quantity', 1)
                else:
                    pid = c
                    qty = 1

                if pid:
                    row_data[f"activity:add_to_cart:{pid}"] = str(qty)
                    date = session['start_time'].split("T")[0]
                    product_daily_metrics[pid][date]['clicks'] += qty

            # ---- add row to batch ----
            batch.put(row_key, row_data)

print("Sessions loaded successfully!")

# ---------------- LOAD TRANSACTIONS ----------------
print("Processing transactions to generate product metrics...")
try:
    with open(TRANSACTIONS_FILE, 'r') as f:
        transactions = json.load(f)
except FileNotFoundError:
    transactions = []
    print("Transactions file not found, skipping transaction-based metrics.")

for txn in transactions:
    date = txn.get('timestamp', '').split("T")[0]
    for item in txn.get('items', []):
        pid = item.get('product_id')
        if not pid or not date:
            continue
        product_daily_metrics[pid][date]['sales'] += item.get('quantity', 1)
        product_daily_metrics[pid][date]['revenue'] += float(item.get('subtotal', 0.0))

# ---------------- WRITE PRODUCT METRICS ----------------
print("Writing aggregated product metrics into product_metrics table...")
with product_table.batch(batch_size=BATCH_SIZE) as batch:
    for pid, dates in product_daily_metrics.items():
        for date, m in dates.items():
            row_key = f"{pid}#{date}"
            batch.put(row_key, {
                'metrics:views': str(m['views']),
                'metrics:clicks': str(m['clicks']),
                'metrics:sales': str(m['sales']),
                'metrics:revenue': str(round(m['revenue'], 2))
            })

print("All product metrics successfully aggregated and written to HBase!")
