# SET 11 - EXPERIMENT 2
# Aim: Plot Budget_Cr against Box_Office_Cr on log-log axes and add a y = x
#      break-even reference line.
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Movie_ID": ["M01","M02","M03","M04","M05","M06"],
    "Budget_Cr": [150,40,90,15,220,20],
    "Box_Office_Cr": [420,95,160,70,310,55]
})

plt.figure(figsize=(7.5, 6))
plt.scatter(df["Budget_Cr"], df["Box_Office_Cr"], s=110, color="#4C78A8", edgecolor="black", zorder=3)
for _, row in df.iterrows():
    plt.annotate(row["Movie_ID"], (row["Budget_Cr"], row["Box_Office_Cr"]),
                 xytext=(6, 4), textcoords="offset points", fontsize=9)

lims = [10, 500]
x_line = np.linspace(lims[0], lims[1], 100)
plt.plot(x_line, x_line, linestyle="--", color="red", label="Break-even (y = x)")
plt.xscale("log")
plt.yscale("log")
plt.xlim(lims)
plt.ylim(lims)
plt.title("Budget vs Box Office Collection (Log-Log Scale)")
plt.xlabel("Budget (Cr, log scale)")
plt.ylabel("Box Office (Cr, log scale)")
plt.legend()
plt.grid(True, which="both", linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print((df["Box_Office_Cr"] > df["Budget_Cr"]).value_counts().rename({True: "Above Break-Even", False: "Below Break-Even"}))
