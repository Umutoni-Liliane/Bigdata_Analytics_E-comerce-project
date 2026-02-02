import happybase

HBASE_HOST = 'localhost'
THRIFT_PORT = 9090

# Connect to HBase
connection = happybase.Connection(HBASE_HOST, port=THRIFT_PORT)
connection.open()

# Tables
user_table = connection.table('user_sessions')
prod_table = connection.table('product_metrics')

# Sample user sessions: first 5 rows
user_stats = {
    'total_sessions': 0,
    'total_products_viewed': 0,
    'total_add_to_cart': 0
}

for i, (key, data) in enumerate(user_table.scan(limit=5)):
    user_stats['total_sessions'] += 1
    # Count viewed products
    user_stats['total_products_viewed'] += len([col for col in data if col.startswith(b'activity:viewed:')])
    # Count add_to_cart
    user_stats['total_add_to_cart'] += sum(int(data[col]) for col in data if col.startswith(b'activity:add_to_cart:'))
    
print("=== User Sessions Summary (sample 5 users) ===")
print(user_stats)

# Sample product metrics: first 5 rows
prod_stats = {
    'total_views': 0,
    'total_clicks': 0,
    'total_sales': 0,
    'total_revenue': 0.0
}

for i, (key, data) in enumerate(prod_table.scan(limit=5)):
    prod_stats['total_views'] += int(data.get(b'metrics:views', b'0'))
    prod_stats['total_clicks'] += int(data.get(b'metrics:clicks', b'0'))
    prod_stats['total_sales'] += int(data.get(b'metrics:sales', b'0'))
    prod_stats['total_revenue'] += float(data.get(b'metrics:revenue', b'0.0'))

print("\n=== Product Metrics Summary (sample 5 products) ===")
print(prod_stats)
