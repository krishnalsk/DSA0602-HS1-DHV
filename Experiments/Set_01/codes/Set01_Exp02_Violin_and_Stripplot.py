# SET 1 - EXPERIMENT 2
# Aim: Compare charging duration by charger type using violin and strip plots.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Charger_Type": ["Fast","Slow","Fast","Slow","Fast","Fast"],
    "Duration_min": [45,120,55,150,50,40]
})
plt.figure(figsize=(8, 5))
sns.violinplot(data=df, x="Charger_Type", y="Duration_min", inner="quartile")
sns.stripplot(data=df, x="Charger_Type", y="Duration_min", jitter=True, color="black")
plt.title("Duration by Charger Type")
plt.xlabel("Charger Type")
plt.ylabel("Duration (minutes)")
plt.tight_layout()
plt.show()
print(df.groupby("Charger_Type")["Duration_min"].median())
