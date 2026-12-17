
import os
import streamlit as st
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("WEATHER_API_KEY")
if not API_KEY:
    try:
        API_KEY = st.secrets["WEATHER_API_KEY"]
    except Exception:
        API_KEY = None

st.set_page_config(page_title="Weather App", page_icon="❤️")

st.title("Weather App ☁️")
st.write("Welcome to the Weather App! This app allows you to check the current weather conditions for any city")

city = st.text_input("Enter a city name:")

API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button("Get Weather")):
 
    responce = requests.get(API_URL)

    if(responce.status_code == 200):
        st.success("wheather data fethched sucessfully")
        data = responce.json()
        print(data)
        st.write(data)
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        weather = data["weather"][0]["main"]
        country = data["sys"]["country"]

        st.subheader(f"weather for {city},{country}")


        col1, col2 = st.columns(2) 
        col3, col4 = st.columns(2) 
        col5, col6 = st.columns(2) 
        col1.metric('Temperature', f'{temperature}°C🔥')
        col2.metric('Humidity', f'{humidity}%💧')
        col3.metric('Wind Speed', f'{wind}m/s🌪')
        col4.metric('Weather', f'{weather}☁')
        col5.metric('city', f'{city}🏕')
        col6.metric('country', f'{country}🌍')
    else:
        st.error("Invalid city Name")