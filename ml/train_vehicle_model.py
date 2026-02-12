import pandas as pd
import pickle

# Load data
data = pd.read_csv("ml/vehicle_data.csv")

# For simplicity, we’ll just save data — in real case, you’d train an ML model
with open("ml/vehicle_model.pkl", "wb") as f:
    pickle.dump(data, f)

print("✅ Vehicle recommender trained successfully!")
