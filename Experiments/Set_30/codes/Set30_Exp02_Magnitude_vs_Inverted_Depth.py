# SET 30 - EXPERIMENT 2
# Aim: Plot Magnitude against Depth_km with the depth axis inverted (ax.invert_yaxis())
#      so that deeper events appear lower, and interpret the pattern.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Event_ID": ["EQ1","EQ2","EQ3","EQ4","EQ5","EQ6"],
    "Region": ["Himalaya","Andaman","Japan","Indonesia","Chile","Turkey"],
    "Depth_km": [10,35,60,120,25,15],
    "Magnitude": [5.4,6.1,6.8,5.9,7.2,5.6]
})

fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(df["Magnitude"], df["Depth_km"], s=110, color="#E45756", edgecolor="black", zorder=3)
for _, row in df.iterrows():
    ax.annotate(f"{row['Event_ID']} ({row['Region']})",
                (row["Magnitude"], row["Depth_km"]),
                xytext=(7, 3), textcoords="offset points", fontsize=9)

ax.invert_yaxis()
ax.set_xlim(5.1, 7.7)
ax.set_ylim(135, 0)
ax.set_title("Earthquake Magnitude vs Depth (Inverted Depth Axis)")
ax.set_xlabel("Magnitude")
ax.set_ylabel("Depth (km) [Surface at Top]")
ax.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(df.sort_values("Depth_km").to_string(index=False))
