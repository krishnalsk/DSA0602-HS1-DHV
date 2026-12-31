# SET 15 - EXPERIMENT 2
# Aim: Convert Likes, Comments, and Shares to percentages for each Platform
#      and draw a 100% stacked bar chart.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Platform": ["Instagram","YouTube","Instagram","X","YouTube","LinkedIn"],
    "Likes": [18500,42000,9200,3100,26500,2400],
    "Comments": [640,2100,310,420,980,180],
    "Shares": [1200,3500,450,900,2200,260]
})

plat = df.groupby("Platform")[["Likes", "Comments", "Shares"]].sum()
pct = plat.div(plat.sum(axis=1), axis=0) * 100
print(pct.round(2))

ax = pct.plot(kind="bar", stacked=True, figsize=(8.5, 5), color=["#4C78A8", "#F58518", "#54A24B"])
plt.ylim(0, 105)
plt.xticks(rotation=0)
plt.ylabel("Share of Interactions (%)")
plt.title("Interaction Mix (Likes, Comments, Shares %) by Platform")
plt.legend(loc="upper right")
plt.tight_layout()
plt.show()
