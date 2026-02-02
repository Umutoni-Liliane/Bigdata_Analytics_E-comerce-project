from pymongo import MongoClient, UpdateOne
from urllib.parse import quote_plus
import time


# --------------------------
# 1. Connect to MongoDB
# --------------------------
username = "Umutoni"
password = "Umutoni@999"
password_escaped = quote_plus(password)

uri = f"mongodb+srv://{username}:{password_escaped}@bigdataanalyticscluster.t1ljwxs.mongodb.net/BigdataAnalytics"
client = MongoClient(uri)
db = client.BigdataAnalytics

print(" Connected successfully!")


# # 2. Embed category info into products
# # --------------------------

# #  Create category mapping
# # --------------------------
# categories_map = {}

# for cat in db.Category.find():
#     categories_map[cat['category_id']] = {
#         "category_id": cat['category_id'],
#         "name": cat['name'],
#         "subcategories": cat.get('subcategories', [])
#     }

# print(f"Category mapping created for {len(categories_map)} categories.")

# # --------------------------
# # Prepare bulk update for products
# # --------------------------
# bulk_ops = []

# for prod in db.Products.find():
#     cat_id = prod.get('category_id')
#     if not cat_id:
#         continue  # skip products without category_id

#     cat = categories_map.get(cat_id)
#     if cat:
#         bulk_ops.append(
#             UpdateOne(
#                 {"_id": prod["_id"]},
#                 {"$set": {"category": cat}, "$unset": {"category_id": ""}}
#             )
#         )

# # --------------------------
# # Execute bulk update
# # --------------------------
# if bulk_ops:
#     result = db.Products.bulk_write(bulk_ops)
#     print(" Bulk update completed:", result.bulk_api_result)
# else:
#     print("No products needed updating.")





# 4. Enrich transactions (o
# ----------------------------
# Add product name and category info to each line item
for txn in db.Transactions.find():
    updated_items = []
    for item in txn.get('items', []):
        prod = db.Products.find_one({"product_id": item['product_id']})
        if prod:
            updated_item = {
                "product_id": item['product_id'],
                "name": prod['name'],
                "category": prod.get('category', {}),
                "quantity": item['quantity'],
                "unit_price": item['unit_price'],
                "subtotal": item['subtotal']
            }
            updated_items.append(updated_item)
        else:
            updated_items.append(item)
    # Update transaction with enriched items
    db.Transactions.update_one(
        {"_id": txn["_id"]},
        {"$set": {"items": updated_items}}
    )

print("Transactions enriched with product info.")