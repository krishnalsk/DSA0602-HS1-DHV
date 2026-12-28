# SET 9 - EXPERIMENT 2
# Aim: Draw a bar chart of mean Temperature_C for occupied and unoccupied readings
#      with error bars showing +/- one standard deviation (plt.bar with yerr).
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Temperature_C": [27.5, 30.1, 28.4, 26.9, 29.3, 31.0],
    "Occupancy": [1, 0, 1, 1, 1, 0]
})
df["Status"] = df["Occupancy"].map({0: "Unoccupied (0)", 1: "Occupied (1)"})
stats = df.groupby("Status")["Temperature_C"].agg(["mean", "std"]).reindex(["Unoccupied (0)", "Occupied (1)"])
print(stats.round(2))

plt.figure(figsize=(7, 5))
bars = plt.bar(stats.index, stats["mean"], yerr=stats["std"], capsize=8,
               color=["#999999", "#4C78A8"], alpha=0.85, edgecolor="black")
for bar, m, s in zip(bars, stats["mean"], stats["std"]):
    plt.text(bar.get_x() + bar.get_width() / 2, m + s + 0.35, f"{m:.2f}°C",
             ha="center", va="bottom", fontweight="bold")
plt.ylim(0, 35)
plt.title("Mean Temperature by Occupancy (±1 SD)")
plt.xlabel("Occupancy Status")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.show()
