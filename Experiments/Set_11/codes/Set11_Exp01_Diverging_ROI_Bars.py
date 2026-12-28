# SET 11 - EXPERIMENT 1
# Aim: Calculate ROI ((Box_Office_Cr - Budget_Cr) / Budget_Cr) and draw a diverging
#      horizontal bar chart of ROI relative to the average ROI.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Movie_ID": ["M01","M02","M03","M04","M05","M06"],
    "Language": ["Tamil","Hindi","Telugu","Malayalam","Hindi","Kannada"],
    "Budget_Cr": [150,40,90,15,220,20],
    "Box_Office_Cr": [420,95,160,70,310,55]
})
df["ROI"] = (df["Box_Office_Cr"] - df["Budget_Cr"]) / df["Budget_Cr"]
avg_roi = df["ROI"].mean()
df["ROI_vs_Avg"] = df["ROI"] - avg_roi
df = df.sort_values("ROI_vs_Avg")

print(df[["Movie_ID", "Language", "ROI", "ROI_vs_Avg"]].round(3).to_string(index=False))
print(f"\nAverage ROI: {avg_roi:.3f} ({avg_roi * 100:.1f}%)")

colors = ["#E45756" if v < 0 else "#4C78A8" for v in df["ROI_vs_Avg"]]
plt.figure(figsize=(8, 5))
bars = plt.barh(df["Movie_ID"] + " (" + df["Language"] + ")", df["ROI_vs_Avg"], color=colors)
plt.axvline(0, color="black", linewidth=1)
for bar, v in zip(bars, df["ROI_vs_Avg"]):
    offset = 0.05 if v >= 0 else -0.05
    ha = "left" if v >= 0 else "right"
    plt.text(v + offset, bar.get_y() + bar.get_height() / 2, f"{v:+.2f}",
             va="center", ha=ha, fontsize=9)
plt.xlim(df["ROI_vs_Avg"].min() - 0.5, df["ROI_vs_Avg"].max() + 0.5)
plt.title(f"ROI Relative to Average ROI ({avg_roi:.2f})")
plt.xlabel("ROI - Average ROI")
plt.ylabel("Movie")
plt.tight_layout()
plt.show()
