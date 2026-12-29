# SET 33 - EXPERIMENT 2
# Aim: Plot Weight_kg against Battery_hrs, draw reference lines at the median
#      of each variable, and identify models in the "light and long-lasting" quadrant.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Model_ID": ["LP1","LP2","LP3","LP4","LP5","LP6"],
    "Segment": ["Budget","Mid","Mid","Premium","Premium","Budget"],
    "Weight_kg": [1.7,1.6,2.1,2.3,1.3,1.8],
    "Battery_hrs": [7,9,6,5,15,6]
})

med_w = df["Weight_kg"].median()
med_b = df["Battery_hrs"].median()
print(f"Median Weight_kg: {med_w:.2f} kg | Median Battery_hrs: {med_b:.2f} hrs")
quad = df[(df["Weight_kg"] <= med_w) & (df["Battery_hrs"] >= med_b)]
print("\nLight and Long-Lasting Quadrant Models:")
print(quad.to_string(index=False))

fig, ax = plt.subplots(figsize=(8.5, 5.5))
colors = ["#54A24B" if (r["Weight_kg"] <= med_w and r["Battery_hrs"] >= med_b) else "#4C78A8"
          for _, r in df.iterrows()]
ax.scatter(df["Weight_kg"], df["Battery_hrs"], s=120, c=colors, edgecolor="black", zorder=3)
for _, row in df.iterrows():
    ax.annotate(f"{row['Model_ID']} ({row['Segment']})",
                (row["Weight_kg"], row["Battery_hrs"]),
                xytext=(7, 4), textcoords="offset points", fontsize=9)

ax.axvline(med_w, color="red", linestyle="--", label=f"Median Weight ({med_w:.2f} kg)")
ax.axhline(med_b, color="purple", linestyle="--", label=f"Median Battery ({med_b:.1f} hrs)")
ax.text(1.22, 12.0, "Light & Long-Lasting\nQuadrant", color="#2E7D32", fontsize=9, fontweight="bold")
ax.set_xlim(1.18, 2.55)
ax.set_ylim(4, 16.5)
ax.set_title("Laptop Weight vs Battery Life (Median Quadrants)")
ax.set_xlabel("Weight (kg)")
ax.set_ylabel("Battery Life (hours)")
ax.legend(loc="upper right")
ax.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()
