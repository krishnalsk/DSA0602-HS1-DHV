# SET 9 - EXPERIMENT 3
# Aim: Create a scatter plot of Light_Lux against CO2_ppm coloured by Occupancy
#      using seaborn's 'colorblind' palette.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Room": ["Living","Living","Bedroom","Bedroom","Kitchen","Kitchen"],
    "CO2_ppm": [620,480,750,910,680,450],
    "Light_Lux": [340,820,150,20,410,760],
    "Occupancy": [1,0,1,1,1,0]
})
df["Occupancy_Status"] = df["Occupancy"].map({0: "Unoccupied (0)", 1: "Occupied (1)"})

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Light_Lux", y="CO2_ppm", hue="Occupancy_Status",
                style="Occupancy_Status", palette="colorblind", s=120)
for _, row in df.iterrows():
    plt.annotate(row["Room"], (row["Light_Lux"], row["CO2_ppm"]),
                 xytext=(6, 4), textcoords="offset points", fontsize=9)
plt.title("Light (Lux) vs CO2 (ppm) by Occupancy (Colorblind Palette)")
plt.xlabel("Light (Lux)")
plt.ylabel("CO2 (ppm)")
plt.legend(title="Occupancy")
plt.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(df[["Room", "Light_Lux", "CO2_ppm", "Occupancy"]].to_string(index=False))
