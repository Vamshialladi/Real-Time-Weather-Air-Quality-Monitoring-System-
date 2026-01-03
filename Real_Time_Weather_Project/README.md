# 🌍 Real-Time Weather Monitoring System

## Overview
This project is a real-time weather monitoring application built using Python.
It allows users to enter any city name and instantly view live weather information
fetched from the OpenWeather public API. The application displays accurate
temperature, humidity, wind speed, and weather conditions through an interactive dashboard.

---

## 🚀 Features
- 🌤 Fetches live weather data using public APIs
- 🌍 Supports any user-entered city
- 🌡 Displays real-time temperature (°C)
- 💧 Shows humidity and wind speed
- 📊 Interactive dashboard using Streamlit
- ⚡ No stale or pre-stored data (real-time API calls)

---

## 🛠 Tech Stack
- Python
- Streamlit
- OpenWeather API
- Requests

---

## 📁 Project Structure
```
Real-Time-Weather-Air-Quality-Monitoring-System/
│
├── dashboard/
│   └── app.py            # Streamlit application
│
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
```

---

## 🔑 Prerequisites
- Python 3.9 or above
- Internet connection
- Free OpenWeather API key

---

## 🔐 How to Get API Key
1. Visit: https://openweathermap.org/api
2. Sign up / log in
3. Go to My API Keys
4. Copy your API key
5. Wait 5–20 minutes for activation

---

## ▶️ How to Run the Application

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Vamshialladi/Real-Time-Weather-Air-Quality-Monitoring-System-.git
cd Real-Time-Weather-Air-Quality-Monitoring-System-
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Add API Key
Open:
dashboard/app.py

Replace:
API_KEY = "YOUR_API_KEY_HERE"

With:
API_KEY = "your_openweather_api_key"

---

### 4️⃣ Run the Application
```bash
cd dashboard
python -m streamlit run app.py
```

---

### 5️⃣ Open in Browser
http://localhost:8501

---

## 🧠 Project Flow
User Input (City)
→ OpenWeather API
→ Python Backend
→ Streamlit Dashboard
→ Live Weather Output

---

## 👤 Author
Alladi Vamshidhar  
GitHub: https://github.com/Vamshialladi

---

⭐ This project demonstrates real-time API integration and interactive data visualization using Python.
