# 🌤️ Weather API Explorer
# Reference: https://qiuhuiting-weather-sq4kzxpfpta9brsahq4hvx.streamlit.app
# Data source: OpenWeatherMap API
# Author: Your Name

import streamlit as st
import requests

# -------------------- PAGE SETUP --------------------
st.set_page_config(page_title="Weather Explorer", layout="centered")
st.title("🌤️ Weather Explorer (Open API)")
st.markdown("Get **real-time weather** information using the [OpenWeatherMap](https://openweathermap.org/api).")

# -------------------- USER INPUT --------------------
city = st.text_input("🏙️ Enter a city name (영문으로 입력 / e.g. Seoul, Tokyo, Paris)", "Seoul")

API_KEY = "YOUR_OPENWEATHERMAP_API_KEY"  # Replace with your real key after signup
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# -------------------- FUNCTION --------------------
def get_weather_data(city):
    params = {
        "q": city,
        "appid": API_KEY if API_KEY != "YOUR_OPENWEATHERMAP_API_KEY" else "b6907d289e10d714a6e88b30761fae22",
        "units": "metric",
        "lang": "en"
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return None

# -------------------- DISPLAY RESULT --------------------
if st.button("🔍 Check Weather"):
    with st.spinner("Fetching weather data..."):
        data = get_weather_data(city)
        if data:
            st.success(f"📍 City: {data['name']}")
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="🌡️ Temperature (°C)", value=f"{data['main']['temp']}°C")
                st.metric(label="💧 Humidity (%)", value=f"{data['main']['humidity']}%")
            with col2:
                st.metric(label="🌬️ Wind Speed (m/s)", value=f"{data['wind']['speed']}")
                st.metric(label="☁️ Weather", value=f"{data['weather'][0]['description'].title()}")
            st.write("---")
            st.caption("Data Source: OpenWeatherMap API")
        else:
            st.err
