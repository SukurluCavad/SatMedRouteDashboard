import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium
import numpy as np

st.set_page_config(layout="wide")

st.title("🚑 SatMed Route Dashboard")

# -----------------------------
# DATA
# -----------------------------
df = pd.read_csv("data.csv")

# Sidebar-da threshold slider
threshold = st.sidebar.slider("Anomaly limit", 50, 100, 70)  # congestion_index_0_100 üçün uyğun limit

# Anomaly sütunu əlavə olunur
df["anomaly"] = df["congestion_index_0_100"] > threshold

# -----------------------------
# KPI
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("🚨 Anomaly count", df["anomaly"].sum())
col2.metric("🚦 Average traffic", round(df["congestion_index_0_100"].mean(), 2))
col3.metric("🚑 Active ambulance", 3)

# -----------------------------
# MAP
# -----------------------------
st.subheader("🗺 Real-time Map")

# Fake koordinatlar əlavə etmək lazımdır, çünki CSV-də lat/lon yoxdur
df["lat"] = 40.4 + np.random.rand(len(df)) * 0.1
df["lon"] = 49.8 + np.random.rand(len(df)) * 0.1

m = folium.Map(location=[40.4093, 49.8671], zoom_start=12)

for i in range(len(df)):
    icon_color = "red" if df["anomaly"][i] else "green"
    folium.Marker(
        location=[df["lat"][i], df["lon"][i]],
        icon=folium.Icon(color=icon_color, icon="plus")
    ).add_to(m)

# Hospital marker
folium.Marker(
    [40.43, 49.88],
    popup="Hospital",
    icon=folium.Icon(color="green")
).add_to(m)

# Sample polyline
folium.PolyLine(
    locations=[[40.41,49.86],[40.43,49.88]],
    color="blue"
).add_to(m)

st_folium(m, width=700)

# -----------------------------
# TRAFFIC CHART
# -----------------------------
st.subheader("📊 Traffic Analysis")

fig = px.bar(df, y="congestion_index_0_100", title="Traffic Levels")
st.plotly_chart(fig)

# -----------------------------
# ANOMALY TABLE
# -----------------------------
st.subheader("🚨 Detected Anomalies")

anomalies = df[df["anomaly"] == True]
st.dataframe(anomalies)

# -----------------------------
# AI PROQNOZ (Real-time)
# -----------------------------
st.subheader("🧠 AI Prediction (Real-time)")

# Son trafik dəyərini götür
latest_traffic = df["congestion_index_0_100"].iloc[-1]  # son row

# Sadə qayda ilə real-time proqnoz
if latest_traffic > threshold:
    prediction = "Traffic will increase"
elif latest_traffic < threshold - 20:
    prediction = "It will remain normal"
else:
    prediction = "Road might be closed"

st.success(f"AI Says (Real-time): {prediction}")