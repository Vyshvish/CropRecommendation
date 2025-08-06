# test_crop_model_input.py

import pandas as pd
import joblib

model = joblib.load("src/crop_model.pkl")


N = float(input("Enter Nitrogen content (N): "))
P = float(input("Enter Phosphorus content (P): "))
K = float(input("Enter Potassium content (K): "))
temp = float(input("Enter Temperature (°C): "))
humidity = float(input("Enter Humidity (%): "))
ph = float(input("Enter pH level: "))
rainfall = float(input("Enter Rainfall (mm): "))

input_data = pd.DataFrame([{
    'N': N,
    'P': P,
    'K': K,
    'temperature': temp,
    'humidity': humidity,
    'ph': ph,
    'rainfall': rainfall
}])

prediction = model.predict(input_data)
print("\n Recommended Crop:", prediction[0])

