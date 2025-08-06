import joblib
import numpy as np

# Load trained model
model = joblib.load("src/crop_model.pkl")

def recommend_crop(N, P, K, temperature, humidity, ph, rainfall):
    features = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
    prediction = model.predict(features)
    return prediction[0]
