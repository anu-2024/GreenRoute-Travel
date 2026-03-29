
import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="GREEN ROUTE", layout="wide")

# ---------- Styling ----------
st.markdown("""
<style>
.stApp{
background: linear-gradient(120deg,#e8f5e9,#ffffff);
}
.main-title{
font-size:42px;
font-weight:700;
color:#1b5e20;
text-align:center;
}
.section{
padding:10px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🌱 GREEN ROUTE – Sustainable Travel Planner</p>', unsafe_allow_html=True)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(BASE_DIR,"..","dataset","city_distances.csv")

data = pd.read_csv(data_path)

cities = sorted(list(set(data["Source"]).union(set(data["Destination"]))))

st.markdown("### Select Travel Route")

col1,col2 = st.columns(2)

with col1:
    source = st.selectbox("🔎 Search or Select From Location", cities)

with col2:
    destination = st.selectbox("🔎 Search or Select Destination", cities)

if source and destination:

    route = data[(data["Source"]==source) & (data["Destination"]==destination)]

    if route.empty:
        route = data[(data["Source"]==destination) & (data["Destination"]==source)]

    if not route.empty:

        distance = float(route.iloc[0]["Distance (km)"])

        st.markdown("### Route Summary")

        col1,col2,col3 = st.columns(3)

        with col1:
            st.metric("Distance (km)", f"{distance:.0f}")

        factors = {
        "Train":41,
        "Bus":105,
        "Car":171,
        "Flight":255
        }

        emissions = {}

        for mode,factor in factors.items():
            emissions[mode] = round((distance*factor)/1000,2)

        best = min(emissions, key=emissions.get)

        with col2:
            st.metric("Recommended Transport", best)

        saved = emissions["Flight"] - emissions[best]

        with col3:
            st.metric("CO₂ Saved vs Flight", f"{saved:.2f} kg")

        df = pd.DataFrame({
        "Transport Mode":list(emissions.keys()),
        "Carbon Emissions (kg CO₂)":list(emissions.values())
        })

        st.markdown("### Carbon Emission Comparison")

        fig = px.bar(
        df,
        x="Transport Mode",
        y="Carbon Emissions (kg CO₂)",
        color="Transport Mode",
        text="Carbon Emissions (kg CO₂)"
        )

        fig.update_layout(showlegend=False)

        st.plotly_chart(fig,use_container_width=True)

        st.success(f"🌱 Best Low‑Carbon Travel Mode: **{best}**")

    else:
        st.warning("Distance data not available for this route in dataset.")
