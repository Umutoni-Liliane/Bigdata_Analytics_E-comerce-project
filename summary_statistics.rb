# =========================================================
# HBase Summary Statistics Script for Report
# Includes scans and count/statistics queries for user_sessions and product_metrics
# =========================================================

# ----------------------------
# 1️⃣ User Sessions
# ----------------------------

# Scan first 5 users (all columns)
scan 'user_sessions', {LIMIT => 5}

# Scan session start/end times only
scan 'user_sessions', {COLUMNS => ['session:start_time', 'session:end_time'], LIMIT => 5}

# Count total rows (approx. total sessions)
count 'user_sessions', INTERVAL => 2000

# Optional: sample count of viewed products and add_to_cart per user
# Using scan to retrieve values
scan 'user_sessions', {COLUMNS => ['activity:viewed:', 'activity:add_to_cart:'], LIMIT => 5}

# ----------------------------
# 2️⃣ Product Metrics
# ----------------------------

# Scan first 5 products (all columns)
scan 'product_metrics', {LIMIT => 5}

# Scan only views and clicks
scan 'product_metrics', {COLUMNS => ['metrics:views', 'metrics:clicks'], LIMIT => 5}

# Scan only sales and revenue
scan 'product_metrics', {COLUMNS => ['metrics:sales', 'metrics:revenue'], LIMIT => 5}

# Count total rows (approx. total product-date combinations)
count 'product_metrics', INTERVAL => 2000

# Optional: get sample sum of views, clicks, sales, revenue for first 5 rows
# Using "scan" with a column filter to approximate totals
scan 'product_metrics', {COLUMNS => ['metrics:views'], LIMIT => 5}
scan 'product_metrics', {COLUMNS => ['metrics:clicks'], LIMIT => 5}
scan 'product_metrics', {COLUMNS => ['metrics:sales'], LIMIT => 5}
scan 'product_metrics', {COLUMNS => ['metrics:revenue'], LIMIT => 5}

# =========================================================
# End of Script
# =========================================================
