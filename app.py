import streamlit as st
import pandas as pd

st.title("🌦️ Real-Time Weather Dashboard")

weather_df = pd.read_csv("weather_data.csv")

st.write(weather_df)

st.bar_chart(weather_df.set_index("City")["Temperature (°C)"])