# SET 28 - EXPERIMENT 1
# Aim: Draw a horizontal bar chart of Salary_LPA by Role with the GenAI Engineer
#      bar in a strong colour and all other bars in grey.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Job_ID": ["J01","J02","J03","J04","J05","J06"],
    "Role": ["Data Analyst","ML Engineer","Data Engineer","GenAI Engineer","BI Developer","Data Scientist"],
    "Salary_LPA": [8,22,20,30,11,26]
}).sort_values("Salary_LPA", ascending=True).reset_index(drop=True)

colors = ["#9E3B00" if r == "GenAI Engineer" else "#BBBBBB" for r in df["Role"]]

fig, ax = plt.subplots(figsize=(8.5, 4.8))
bars = ax.barh(df["Role"], df["Salary_LPA"], color=colors)
ax.bar_label(bars, fmt="%.0f LPA", padding=4, fontsize=9)
ax.set_xlim(0, 35)
ax.set_xlabel("Salary (LPA)")
ax.set_title("Salary by Tech Role (Highlighting GenAI Engineer)")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.show()

print(df.sort_values("Salary_LPA", ascending=False).to_string(index=False))
