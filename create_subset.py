# create_subset_sessions.py
import json

# Path to your full Sessions dataset
input_path = "C:/Bigdata_analytics_project/data/sessions.json"

# Path to save the subset
output_path = "C:/Bigdata_analytics_project/data/sessions_subset.json"

# Number of rows you want in the subset
subset_size = 1000

# Load the full Sessions file
with open(input_path, "r", encoding="utf-8") as f:
    all_sessions = json.load(f)


# Take the first 500 rows
subset_sessions = all_sessions[:subset_size]

# Save the subset to a new JSON file
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(subset_sessions, f, indent=2)

print(f"✅ Subset created with {len(subset_sessions)} sessions at:")
print(output_path)
