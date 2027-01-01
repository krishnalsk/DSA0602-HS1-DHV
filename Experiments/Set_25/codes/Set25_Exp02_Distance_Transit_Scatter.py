# SET 25 - EXPERIMENT 2
# Aim: Plot Distance_km against Transit_Days with seaborn.scatterplot(hue='Mode',
#      style='On_Time') and interpret the speed of each mode.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Shipment_ID": ["SH1","SH2","SH3","SH4","SH5","SH6"],
    "Mode": ["Rail","Road","Road","Air","Rail","Road"],
    "Distance_km": [2180,1960,350,1900,1400,2180],
    "Transit_Days": [4,6,1,1,3,7],
    "On_Time": ["Yes","No","Yes","Yes","Yes","No"]
})
df["Speed_km_day"] = df["Distance_km"] / df["Transit_Days"]
print(df[["Shipment_ID", "Mode", "Distance_km", "Transit_Days", "On_Time", "Speed_km_day"]].round(1).to_string(index=False))

plt.figure(figsize=(8.5, 5))
sns.scatterplot(data=df, x="Distance_km", y="Transit_Days", hue="Mode", style="On_Time",
                palette="colorblind", s=140)
for _, r in df.iterrows():
    plt.annotate(r["Shipment_ID"], (r["Distance_km"], r["Transit_Days"]),
                 xytext=(7, 4), textcoords="offset points", fontsize=9)
plt.xlim(150, 2400)
plt.ylim(0.2, 7.8)
plt.title("Shipment Distance vs Transit Days (by Mode & On-Time Status)")
plt.xlabel("Distance (km)")
plt.ylabel("Transit Time (days)")
plt.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()
