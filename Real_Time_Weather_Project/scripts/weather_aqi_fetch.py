
import requests
import pandas as pd
from datetime import datetime

API_KEY = "YOUR_API_KEY"
CITY = "Hyderabad"

# Weather API
weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
weather_json = requests.get(weather_url).json()

weather_data = {
    "City": CITY,
    "Temperature": weather_json["main"]["temp"],
    "Humidity": weather_json["main"]["humidity"],
    "WindSpeed": weather_json["wind"]["speed"],
    "Condition": weather_json["weather"][0]["main"],
    "Timestamp": datetime.now()
}

df_weather = pd.DataFrame([weather_data])
df_weather.to_csv("../data/weather_data.csv", mode="a", index=False, header=False)

print("Weather data updated successfully")
