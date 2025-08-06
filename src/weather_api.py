import requests

def get_weather_by_pin(pin_code, api_key):
    # Step 1: Get latitude & longitude from PIN code
    geo_url = f"http://api.openweathermap.org/geo/1.0/zip?zip={pin_code},IN&appid={api_key}"
    geo_res = requests.get(geo_url).json()

    # Error handling if pin is invalid
    if "lat" not in geo_res:
        return None, "Invalid PIN code or data not found"

    lat = geo_res["lat"]
    lon = geo_res["lon"]

    # Step 2: Get weather data using lat/lon
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
    weather_res = requests.get(weather_url).json()

    # Step 3: Extract required values
    result = {
        "location": geo_res.get("name", "Unknown"),
        "temperature": weather_res["main"]["temp"],
        "humidity": weather_res["main"]["humidity"],
        "condition": weather_res["weather"][0]["description"],
    }

    return result, None

