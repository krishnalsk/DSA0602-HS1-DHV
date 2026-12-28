# SET 7 - EXPERIMENT 3
# Aim: Standardise numeric variables with scipy.stats.zscore() and draw a heatmap
#      (User x Variable) with the 'RdBu_r' colormap centred at zero (center=0).
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import zscore

df = pd.DataFrame({
    "User_ID": ["W01","W02","W03","W04","W05","W06"],
    "Age": [24,31,45,27,38,52],
    "Daily_Steps": [9500,6200,11200,4300,8100,7400],
    "Active_Minutes": [62,35,80,20,55,48],
    "Calories_Burned": [2150,2400,2300,2050,2000,2250],
    "Sleep_Hours": [7.2,6.1,7.8,5.5,6.9,6.4],
    "Resting_HR": [64,72,60,78,66,70]
}).set_index("User_ID")

z_df = df.apply(zscore)
print("Standardised Z-Scores:\n", z_df.round(2))

plt.figure(figsize=(9, 5))
sns.heatmap(z_df, annot=True, fmt=".2f", cmap="RdBu_r", center=0)
plt.title("Standardised Fitness Profile Heatmap (User x Variable)")
plt.ylabel("User ID")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.show()
