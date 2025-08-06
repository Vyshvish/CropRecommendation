import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Step 1: Load dataset
df = pd.read_csv("data/crop_recommendation.csv")

# Step 2: Split X and y
X = df.drop("label", axis=1)
y = df["label"]

# Step 3: Train model
model = RandomForestClassifier()
model.fit(X, y)

# Step 4: Save model
joblib.dump(model, "src/crop_model.pkl")
print("Model trained and saved successfully!")
