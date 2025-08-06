from src.weather_api import get_weather_by_pin # type: ignore

api_key = "a7d4e65583c1489d881133851252207"
pin_code = "560001"

data, error = get_weather_by_pin(pin_code, api_key)

if error:
    print("Error:", error)
else:
    print("Weather Data:")
    print("Location:", data["location"])
    print("Temperature:", data["temperature"], "°C")
    print("Humidity:", data["humidity"], "%")
    print("Condition:", data["condition"].title())


