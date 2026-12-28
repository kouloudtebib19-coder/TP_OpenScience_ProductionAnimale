
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Production Animale - OpenScience")
st.write("TP OpenScience - Analyse de 10 animaux")

df = pd.read_csv("animaux.csv")
st.dataframe(df)

st.subheader("Statistiques")
st.write(df.describe())

st.subheader("Poids moyen :")
st.write(df["Poids_kg"].mean())

st.subheader("Distribution du poids")
fig, ax = plt.subplots()
sns.histplot(data=df, x="Poids_kg", kde=True, ax=ax)
st.pyplot(fig)

st.subheader("Consommation et gain de poids")
fig2, ax2 = plt.subplots()
sns.scatterplot(data=df, x="Consommation_kg_j", y="Gain_poids_kg", hue="Performance", ax=ax2)
st.pyplot(fig2)

st.subheader("Gain selon la performance")
fig3, ax3 = plt.subplots()
sns.boxplot(data=df, x="Performance", y="Gain_poids_kg", ax=ax3)
st.pyplot(fig3)
