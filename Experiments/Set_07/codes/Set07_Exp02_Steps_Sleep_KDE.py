# SET 7 - EXPERIMENT 2
# Aim: Create a scatter plot of Daily_Steps against Sleep_Hours with alpha=0.6
#      and overlay density contour lines with seaborn.kdeplot().
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "User_ID": ["W01","W02","W03","W04","W05","W06"],
    "Daily_Steps": [9500,6200,11200,4300,8100,7400],
    "Sleep_Hours": [7.2,6.1,7.8,5.5,6.9,6.4]
})

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Daily_Steps", y="Sleep_Hours", s=100, alpha=0.6, color="tab:blue", label="Users")
sns.kdeplot(data=df, x="Daily_Steps", y="Sleep_Hours", levels=5, color="tab:red", linewidths=1.2)
for _, row in df.iterrows():
    plt.annotate(row["User_ID"], (row["Daily_Steps"], row["Sleep_Hours"]),
                 xytext=(6, 4), textcoords="offset points", fontsize=9)
plt.title("Daily Steps vs Sleep Hours with Density Contours")
plt.xlabel("Daily Steps")
plt.ylabel("Sleep Hours")
plt.tight_layout()
plt.show()

print("Correlation (Daily_Steps vs Sleep_Hours):", round(df["Daily_Steps"].corr(df["Sleep_Hours"]), 4))
