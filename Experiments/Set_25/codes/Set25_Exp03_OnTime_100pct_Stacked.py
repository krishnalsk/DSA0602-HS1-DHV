# SET 25 - EXPERIMENT 3
# Aim: Use pandas.crosstab(normalize='index') to draw a 100% stacked bar chart
#      of On_Time status by Mode and label the on-time percentage.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Mode": ["Rail","Road","Road","Air","Rail","Road"],
    "On_Time": ["Yes","No","Yes","Yes","Yes","No"]
})

ct = pd.crosstab(df["Mode"], df["On_Time"], normalize="index") * 100
ct = ct[["Yes", "No"]]
print(ct.round(2))

ax = ct.plot(kind="bar", stacked=True, figsize=(7.5, 5), color=["#009E73", "#E45756"])
for i, mode in enumerate(ct.index):
    yes_pct = ct.loc[mode, "Yes"]
    ax.text(i, yes_pct / 2, f"{yes_pct:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=10)
plt.ylim(0, 108)
plt.xticks(rotation=0)
plt.ylabel("Percentage of Shipments (%)")
plt.title("On-Time Delivery Rate by Transport Mode")
plt.legend(title="On Time", loc="upper right")
plt.tight_layout()
plt.show()
