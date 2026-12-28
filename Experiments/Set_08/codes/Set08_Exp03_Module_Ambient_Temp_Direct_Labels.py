# SET 8 - EXPERIMENT 3
# Aim: Plot Module_Temp_C and Ambient_Temp_C over the three days for each plant
#      as a line chart, placing direct text labels at the line ends instead of a legend.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Date": ["2025-04-01","2025-04-01","2025-04-02","2025-04-02","2025-04-03","2025-04-03"],
    "Plant": ["Plant_A","Plant_B","Plant_A","Plant_B","Plant_A","Plant_B"],
    "Module_Temp_C": [48,45,39,41,51,44],
    "Ambient_Temp_C": [34,33,30,31,35,32]
})

fig, ax = plt.subplots(figsize=(9, 5))
styles = {
    ("Plant_A", "Module_Temp_C"): ("tab:red", "-", "Plant A - Module"),
    ("Plant_B", "Module_Temp_C"): ("tab:orange", "-", "Plant B - Module"),
    ("Plant_A", "Ambient_Temp_C"): ("tab:blue", "--", "Plant A - Ambient"),
    ("Plant_B", "Ambient_Temp_C"): ("tab:cyan", "--", "Plant B - Ambient"),
}

for (plant, col), (color, ls, label) in styles.items():
    sub = df[df["Plant"] == plant].sort_values("Date")
    ax.plot(sub["Date"], sub[col], marker="o", color=color, linestyle=ls)
    ax.text(len(sub) - 1 + 0.05, sub[col].iloc[-1], label,
            color=color, va="center", fontsize=9, fontweight="bold")

ax.set_xlim(-0.1, 2.75)
ax.set_title("Module and Ambient Temperature by Plant (Direct Labels)")
ax.set_xlabel("Date")
ax.set_ylabel("Temperature (°C)")
ax.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(df.to_string(index=False))
