# SET 2 - EXPERIMENT 1
# Aim: Melt pollutant columns and plot grouped bars with a 60 µg/m³ reference line.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "City":["Delhi","Delhi","Mumbai","Mumbai","Kolkata","Kolkata"],
    "Station":["Anand Vihar","RK Puram","Bandra","Colaba","Ballygunge","Jadavpur"],
    "PM2_5":[245,42,98,28,160,35],
    "PM10":[410,95,180,60,260,80],
    "NO2":[68,30,45,22,55,25]
})
long_df = df.melt(id_vars=["City","Station"], value_vars=["PM2_5","PM10","NO2"],
                  var_name="Pollutant", value_name="Level")
plt.figure(figsize=(12, 6))
ax = sns.barplot(data=long_df, x="Station", y="Level", hue="Pollutant")
ax.axhline(60, linestyle="--", color="red", label="Reference 60")
plt.xticks(rotation=25, ha="right")
plt.title("Pollutant Levels by Station")
plt.ylabel("Level (µg/m³)")
plt.tight_layout()
plt.show()
print(long_df[long_df["Level"] > 60][["Station","Pollutant","Level"]])
