import streamlit as st
import plotly.express as px

st.set_page_config(page_title="🏀🌌 Basketball Universe", layout="wide")

st.title("🏀🌌 Mein Basketball Universe Dashboard")

st.sidebar.title("Themen")
seite = st.sidebar.selectbox("Wähle", ["Meine Stats", "Weltraum", "Umwelt"])

if seite == "Meine Stats":
    st.header("Meine Basketball Stats")
    spiele = ["Spiel 1", "Spiel 2", "Spiel 3", "Spiel 4", "Spiel 5"]
    punkte = [15, 22, 18, 27, 30]
    
    fig = px.bar(x=spiele, y=punkte, title="Punkte pro Spiel")
    st.plotly_chart(fig, use_container_width=True)
    
    st.success("Das ist nur der Anfang – wir bauen das zusammen richtig groß aus!")
