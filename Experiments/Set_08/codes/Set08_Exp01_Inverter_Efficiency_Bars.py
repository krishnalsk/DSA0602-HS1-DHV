# SET 8 - EXPERIMENT 1
# Aim: Calculate inverter efficiency (AC_Power_kW / DC_Power_kW * 100) and draw
#      a grouped bar chart by Date and Plant with seaborn.barplot(hue='Plant').
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Date": ["2025-04-01","2025-04-01","2025-04-02","2025-04-02","2025-04-03","2025-04-03"],
    "Plant": ["Plant_A","Plant_B","Plant_A","Plant_B","Plant_A","Plant_B"],
    "DC_Power_kW": [410,372,265,300,438,341],
    "AC_Power_kW": [395,356,252,287,421,327]
})
df["Efficiency_pct"] = (df["AC_Power_kW"] / df["DC_Power_kW"]) * 100
print(df[["Date", "Plant", "DC_Power_kW", "AC_Power_kW", "Efficiency_pct"]].round(2))

plt.figure(figsize=(8, 5))
ax = sns.barplot(data=df, x="Date", y="Efficiency_pct", hue="Plant")
for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=3, fontsize=9)
plt.ylim(93, 97.5)
plt.title("Inverter Efficiency by Date and Plant")
plt.xlabel("Date")
plt.ylabel("Inverter Efficiency (%)")
plt.tight_layout()
plt.show()
