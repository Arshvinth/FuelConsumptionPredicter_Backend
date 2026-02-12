import sys, json, pandas as pd

# Load input JSON from Node.js
user_input = json.loads(sys.argv[1])

# Load vehicle dataset
data = pd.read_csv("ml/vehicle_data.csv")

# Basic filtering logic
filtered = data.copy()

if "Seats" in user_input:
    filtered = filtered[filtered["Seats"] >= int(user_input["Seats"])]

if "EngineCC" in user_input:
    filtered = filtered[filtered["EngineCC"] <= int(user_input["EngineCC"])]

if "FuelType" in user_input and user_input["FuelType"]:
    filtered = filtered[filtered["FuelType"].str.lower() == user_input["FuelType"].lower()]

if "UseType" in user_input and user_input["UseType"]:
    filtered = filtered[filtered["UseType"].str.lower() == user_input["UseType"].lower()]

if "Category" in user_input and user_input["Category"]:
    filtered = filtered[filtered["Category"].str.lower() == user_input["Category"].lower()]

# Example: Add a fake AI "suitability score"
filtered["SuitabilityScore"] = 100 - (filtered["Price"] / 200000)

# Sort descending by suitability
filtered = filtered.sort_values(by="SuitabilityScore", ascending=False)

# Return JSON
print(filtered.to_json(orient="records"))
