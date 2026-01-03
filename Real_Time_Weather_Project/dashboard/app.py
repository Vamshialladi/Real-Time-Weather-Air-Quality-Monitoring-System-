import streamlit as st
import requests
from datetime import datetime

st.set_page_config(page_title="Weather & AQI Dashboard", layout="wide")
st.title("🌍 Real-Time Weather & Air Quality Monitoring System")

# ---------- CONFIG ----------
API_KEY = "86d249c6179addb8ef48d3ccee8c2baf"


# ---------- USER INPUT ----------
st.markdown("### 🔎 Check weather for any city")
city = st.text_input("Enter City Name", placeholder="e.g., Hyderabad, Delhi, London")

if city:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        temp = round(data["main"]["temp"], 1)
        humidity = data["main"]["humidity"]
        wind = round(data["wind"]["speed"], 1)
        condition = data["weather"][0]["description"].title()

        # ---------- DASHBOARD KPIs ----------
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("🌡 Temperature (°C)", temp)
        col2.metric("💧 Humidity (%)", humidity)
        col3.metric("🌬 Wind Speed (m/s)", wind)
        col4.metric("☁ Weather", condition)

        st.info(
            f"📍 Showing **live weather data** for **{city.title()}** "
            f"as of {datetime.now().strftime('%d %b %Y, %H:%M:%S')}"
        )

    elif response.status_code == 404:
        st.error("❌ City not found. Please check the spelling and try again.")
    else:
        st.error("⚠️ Unable to fetch data right now. Try again later.")
