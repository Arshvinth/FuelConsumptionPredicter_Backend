import sys, json, joblib, pandas as pd

# Load trained model
model = joblib.load("ml/model.pkl")

# Read user input from Node.js
input_data = json.loads(sys.argv[1])
df = pd.DataFrame([input_data])

# Predict
score = model.predict(df)[0]

# Print output (Node reads this)
print(json.dumps({"suitability_score": float(score)}))
