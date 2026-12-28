# Dashboard - Production Animale
# Auteure : Kouloud Tebib - TP OpenScience

import streamlit as st
import pandas as pd

st.title("Dashboard - Production Animale")
st.write("TP OpenScience - Universite de Batna")

data = {
    "Vache": ["V1", "V2", "V3", "V4", "V5"],
    "Production_Lait_L": [22.5, 18.0, 25.3, 19.8, 21.2],
    "Poids_kg": [550, 520, 600, 540, 580]
}

df = pd.DataFrame(data)
st.dataframe(df)

st.subheader("Production moyenne")
st.metric("Moyenne Lait", f"{df['Production_Lait_L'].mean():.2f} L")

st.subheader("Graphique")
st.bar_chart(df.set_index("Vache")["Production_Lait_L"])

st.success("Dashboard pret !")
