# Analyse de donnees - Production Animale
# Auteure : Kouloud Tebib - TP OpenScience

import pandas as pd
import matplotlib.pyplot as plt

# Donnees d'exemple : production laitiere
data = {
    "Vache": ["V1", "V2", "V3", "V4", "V5"],
    "Production_Lait_L": [22.5, 18.0, 25.3, 19.8, 21.2],
    "Poids_kg": [550, 520, 600, 540, 580]
}

df = pd.DataFrame(data)
print(df)
print("Moyenne production :", df["Production_Lait_L"].mean())
print("Production totale :", df["Production_Lait_L"].sum())

# Graphique
plt.bar(df["Vache"], df["Production_Lait_L"])
plt.title("Production laitiere par vache")
plt.xlabel("Vache")
plt.ylabel("Lait (L)")
plt.savefig("figures_production.png")
plt.show()
print("Graphique sauvegarde !")
