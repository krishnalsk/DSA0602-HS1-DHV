# SET 13 - EXPERIMENT 2
# Aim: Create a boxplot of Discount_pct by Returned with seaborn and overlay
#      individual orders with stripplot().
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Order_ID": ["R01","R02","R03","R04","R05","R06"],
    "Discount_pct": [40,10,50,20,15,30],
    "Returned": ["Yes","No","Yes","No","Yes","No"]
})

plt.figure(figsize=(7.5, 5))
sns.boxplot(data=df, x="Returned", y="Discount_pct", hue="Returned", palette="Set2", legend=False)
sns.stripplot(data=df, x="Returned", y="Discount_pct", jitter=True, color="black", size=8)
plt.title("Discount (%) by Return Status")
plt.xlabel("Returned")
plt.ylabel("Discount (%)")
plt.tight_layout()
plt.show()

print(df.groupby("Returned")["Discount_pct"].agg(["mean", "median", "min", "max"]))
