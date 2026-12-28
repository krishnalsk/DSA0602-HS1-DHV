# SET 4 - EXPERIMENT 2
# Aim: Bubble chart distance vs delivery time, size by order value, colour by rating.
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.DataFrame({
    "Distance_km":[3.2,6.5,4.8,8.1,2.4,5.6],
    "Delivery_Time_min":[28,45,38,52,22,47],
    "Order_Value_Rs":[340,520,610,480,690,560],
    "Rating":[4.6,3.9,4.3,3.5,4.8,4.0]
})
plt.figure(figsize=(8, 5))
sc = plt.scatter(df["Distance_km"], df["Delivery_Time_min"],
                 s=df["Order_Value_Rs"], c=df["Rating"], cmap="viridis", alpha=0.75)
plt.colorbar(sc, label="Rating")
m, b = np.polyfit(df["Distance_km"], df["Delivery_Time_min"], 1)
x = np.linspace(df["Distance_km"].min(), df["Distance_km"].max(), 100)
plt.plot(x, m*x+b, color="red", label="Regression")
plt.xlabel("Distance (km)")
plt.ylabel("Delivery Time (min)")
plt.title("Delivery Distance vs Time")
plt.legend()
plt.tight_layout()
plt.show()
print("Regression slope:", round(m, 3))
