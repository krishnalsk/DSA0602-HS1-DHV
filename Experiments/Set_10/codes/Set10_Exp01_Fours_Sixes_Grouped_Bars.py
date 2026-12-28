# SET 10 - EXPERIMENT 1
# Aim: Draw a grouped bar chart of Fours and Sixes for every player using numpy
#      offsets for bar positions in Matplotlib, and identify the most boundary-dependent batter.
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Player_ID": ["P01","P02","P03","P04","P05","P06"],
    "Runs": [520,410,610,260,380,210],
    "Fours": [48,30,55,15,28,12],
    "Sixes": [22,25,30,21,14,16]
})
df["Boundary_Runs"] = 4 * df["Fours"] + 6 * df["Sixes"]
df["Boundary_Share_pct"] = (df["Boundary_Runs"] / df["Runs"]) * 100
print(df[["Player_ID", "Fours", "Sixes", "Boundary_Runs", "Boundary_Share_pct"]].round(2).to_string(index=False))

x = np.arange(len(df))
width = 0.35

fig, ax = plt.subplots(figsize=(9, 5))
b1 = ax.bar(x - width / 2, df["Fours"], width, label="Fours", color="#4C78A8")
b2 = ax.bar(x + width / 2, df["Sixes"], width, label="Sixes", color="#F58518")
ax.bar_label(b1, padding=3, fontsize=9)
ax.bar_label(b2, padding=3, fontsize=9)
ax.set_xticks(x)
ax.set_xticklabels(df["Player_ID"])
ax.set_xlabel("Player ID")
ax.set_ylabel("Count")
ax.set_title("Fours and Sixes by Player (Grouped Bar Chart)")
ax.legend()
plt.tight_layout()
plt.show()
