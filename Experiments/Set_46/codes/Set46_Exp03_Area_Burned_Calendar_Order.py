# SET 46 - EXPERIMENT 3
# Aim: Draw a bar chart of Area_Burned_ha by Month in calendar order (ordered
#      Categorical), coloured by season, and describe the fire season.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Incident_ID": ["FF1","FF2","FF3","FF4","FF5","FF6"],
    "Month": ["Apr","Mar","May","Jun","Feb","Apr"],
    "Area_Burned_ha": [450,820,1250,120,60,980]
})
season_map = {"Feb": "Winter", "Mar": "Summer", "Apr": "Summer", "May": "Summer", "Jun": "Monsoon"}
df["Season"] = df["Month"].map(season_map)

cal_order = ["Feb", "Mar", "Apr", "May", "Jun"]
df["Month"] = pd.Categorical(df["Month"], categories=cal_order, ordered=True)
monthly = df.groupby(["Month", "Season"], observed=True)["Area_Burned_ha"].sum().reset_index()
print(monthly.to_string(index=False))

plt.figure(figsize=(8.5, 5))
ax = sns.barplot(data=monthly, x="Month", y="Area_Burned_ha", hue="Season",
                 palette={"Winter": "#4C78A8", "Summer": "#D55E00", "Monsoon": "#009E73"}, dodge=False)
for c in ax.containers:
    ax.bar_label(c, fmt="%.0f ha", padding=3, fontsize=9)
plt.ylim(0, 1650)
plt.title("Forest Area Burned by Month (Calendar Order, Coloured by Season)")
plt.xlabel("Month (Calendar Order)")
plt.ylabel("Total Area Burned (ha)")
plt.tight_layout()
plt.show()
