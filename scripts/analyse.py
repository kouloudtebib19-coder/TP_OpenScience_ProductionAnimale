import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/animaux.csv")

print(df.head())
print(df.shape)
print(df.info())
print(df.describe())

print("Nombre d'animaux :", len(df))
print("Poids moyen :", df["Poids_kg"].mean())
print("Gain moyen :", df["Gain_poids_kg"].mean())
print("Consommation moyenne :", df["Consommation_kg_j"].mean())

sns.histplot(data=df, x="Poids_kg", kde=True)
plt.title("Distribution du poids des animaux")
plt.show()

sns.scatterplot(data=df, x="Consommation_kg_j", y="Gain_poids_kg", hue="Performance")
plt.title("Consommation et gain de poids")
plt.show()

sns.boxplot(data=df, x="Performance", y="Gain_poids_kg")
plt.title("Gain de poids selon la performance")
plt.show()
