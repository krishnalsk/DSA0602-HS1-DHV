# SET 5 - EXPERIMENT 3
# Aim: Plot surge multiplier by pickup hour; highlight surge > 1.4 and annotate max.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Pickup_Hour":[9,18,13,21,8,19],
    "Surge_Multiplier":[1.0,1.6,1.0,1.8,1.2,1.5]
})
df = df.sort_values("Pickup_Hour").reset_index(drop=True)
colors = ["red" if value > 1.4 else "gray" for value in df["Surge_Multiplier"]]
plt.figure(figsize=(8,5))
plt.plot(df["Pickup_Hour"], df["Surge_Multiplier"], color="lightgray", zorder=1)
plt.scatter(df["Pickup_Hour"], df["Surge_Multiplier"], c=colors, zorder=2)
idx = df["Surge_Multiplier"].idxmax()
plt.annotate("Highest surge", (df.loc[idx,"Pickup_Hour"], df.loc[idx,"Surge_Multiplier"]),
             xytext=(-15,-15), textcoords="offset points", ha="right",
             arrowprops={"arrowstyle":"->"})
plt.xlabel("Pickup Hour")
plt.ylabel("Surge Multiplier")
plt.title("Surge Multiplier by Pickup Hour")
plt.tight_layout()
plt.show()
