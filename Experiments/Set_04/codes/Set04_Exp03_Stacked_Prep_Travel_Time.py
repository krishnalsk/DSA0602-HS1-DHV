# SET 4 - EXPERIMENT 3
# Aim: Calculate road travel time and show preparation/travel time as stacked bars.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Order_ID":["O01","O02","O03","O04","O05","O06"],
    "Prep_Time_min":[12,18,20,15,10,22],
    "Delivery_Time_min":[28,45,38,52,22,47]
}).set_index("Order_ID")
df["Travel_Time_min"] = df["Delivery_Time_min"] - df["Prep_Time_min"]
df[["Prep_Time_min","Travel_Time_min"]].plot(kind="bar", stacked=True, figsize=(9,5))
plt.ylabel("Minutes")
plt.title("Preparation and Travel Time by Order")
plt.tight_layout()
plt.show()
print(df.sort_values("Travel_Time_min", ascending=False))
