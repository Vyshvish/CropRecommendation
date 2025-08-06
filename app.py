import streamlit as st
import pandas as pd
import joblib
import requests
import matplotlib.pyplot as plt

# Load model
model = joblib.load("src/crop_model.pkl")

# WeatherAPI Key
WEATHER_API_KEY = "a7d4e65583c1489d881133851252207"

# Function to fetch weather
def get_weather_by_city(city_name):
    try:
        url = f"http://api.weatherapi.com/v1/forecast.json?key={WEATHER_API_KEY}&q={city_name}&days=1&aqi=no"
        response = requests.get(url)
        data = response.json()
        if "error" in data:
            st.error(f"WeatherAPI Error: {data['error']['message']}")
            return None, None, None

        if "forecast" in data:
            temp = data["forecast"]["forecastday"][0]["day"]["avgtemp_c"]
            humid = data["forecast"]["forecastday"][0]["day"]["avghumidity"]
            rainfall = data["forecast"]["forecastday"][0]["day"]["totalprecip_mm"]
            return temp, humid, rainfall
        else:
            return None, None, None
    except Exception as e:
        print(f"Error: {e}")
        return None, None, None

# Streamlit UI
st.set_page_config(page_title="Smart Crop Recommendation", page_icon="🌾")
st.markdown("## 🌾 Smart Crop Recommendation System")
st.markdown("Enter your city name and soil details to get the best crop suggestion for your land.")

# Session state setup
if "temperature" not in st.session_state:
    st.session_state.temperature = None
    st.session_state.humidity = None
    st.session_state.rainfall = None

# Step 1: Get Weather
# Step 1: Get Weather
city_name = st.text_input("🏙️ Enter Your City Name (e.g. Bangalore)")
if st.button("🌦️ Fetch Weather"):
    if city_name:
        temp, humid, rainfall = get_weather_by_city(city_name)
        if temp is not None:
            st.session_state.temperature = temp
            st.session_state.humidity = humid
            st.session_state.rainfall = rainfall
            st.success(f"✅ Weather Data: Temperature = {temp}°C, Humidity = {humid}%, Rainfall = {rainfall} mm")
        else:
            st.warning("⚠️ Could not fetch weather. Try a major city or check your spelling.")
    else:
        st.error("❗Please enter a city name.")

# Step 2: Show Soil Inputs + Predict
if st.session_state.temperature is not None:
    st.markdown("###  Enter Soil Details:")
    n = st.number_input("Nitrogen (N)", min_value=0, max_value=140, value=50)
    p = st.number_input("Phosphorus (P)", min_value=0, max_value=140, value=50)
    k = st.number_input("Potassium (K)", min_value=0, max_value=140, value=50)
    ph = st.number_input("Soil pH", min_value=3.5, max_value=9.5, value=6.5)

    if st.button("🌱 Predict Crop"):
        input_df = pd.DataFrame({
            "N": [n],
            "P": [p],
            "K": [k],
            "temperature": [st.session_state.temperature],
            "humidity": [st.session_state.humidity],
            "ph": [ph],
            "rainfall": [st.session_state.rainfall]  # Placeholder rainfall
        })

        # Get top 3 crops using model probabilities
        try:
            probs = model.predict_proba(input_df)[0]
            classes = model.classes_
            crop_probs = list(zip(classes, probs))
            sorted_crops = sorted(crop_probs, key=lambda x: x[1], reverse=True)
            top_crops = sorted_crops[:3]

            st.markdown("### 🌾 Recommended Crops:")
            for crop, prob in top_crops:
                st.markdown(f"- 🌱 **{crop.upper()}** (Confidence: {prob:.2f})")

            # 📊 Bar chart visualization
            top_crop_names = [crop.upper() for crop, _ in top_crops]
            top_crop_probs = [prob for _, prob in top_crops]

            fig, ax = plt.subplots()
            ax.barh(top_crop_names, top_crop_probs, color='forestgreen')
            ax.set_xlabel("Confidence Score")
            ax.set_title("Top Crop Recommendations")
            ax.invert_yaxis()  # Highest confidence at the top
            st.pyplot(fig)

        except Exception as e:
            st.error(f" Prediction failed: {e}")