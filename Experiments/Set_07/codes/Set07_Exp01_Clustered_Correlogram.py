# SET 7 - EXPERIMENT 1
# Aim: Compute the correlation matrix of all numeric variables and draw a clustered
#      correlogram with seaborn.clustermap() using the 'coolwarm' colormap.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "User_ID": ["W01","W02","W03","W04","W05","W06"],
    "Gender": ["Female","Male","Female","Male","Female","Male"],
    "Age": [24,31,45,27,38,52],
    "Daily_Steps": [9500,6200,11200,4300,8100,7400],
    "Active_Minutes": [62,35,80,20,55,48],
    "Calories_Burned": [2150,2400,2300,2050,2000,2250],
    "Sleep_Hours": [7.2,6.1,7.8,5.5,6.9,6.4],
    "Resting_HR": [64,72,60,78,66,70]
})

num_cols = ["Age", "Daily_Steps", "Active_Minutes", "Calories_Burned", "Sleep_Hours", "Resting_HR"]
corr = df[num_cols].corr()
print("Correlation Matrix:\n", corr.round(3))

g = sns.clustermap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, vmin=-1, vmax=1, figsize=(8, 7))
g.fig.suptitle("Clustered Correlogram of Fitness Tracker Variables", y=1.02)
plt.show()
