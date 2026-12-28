# SET 3 - EXPERIMENT 3
# Aim: Compare crop yield by irrigation status using a boxplot with group means.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Irrigation":["Yes","Yes","No","No","Yes","Yes"],
    "Yield_t_ha":[4.8,4.1,1.9,2.3,4.5,4.4]
})
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x="Irrigation", y="Yield_t_ha", showmeans=True)
sns.stripplot(data=df, x="Irrigation", y="Yield_t_ha", jitter=True, color="black")
plt.title("Yield by Irrigation")
plt.tight_layout()
plt.show()
print(df.groupby("Irrigation")["Yield_t_ha"].mean())
