# SET 5 - EXPERIMENT 2
# Aim: Compare distance-fare relationship on linear and logarithmic axes.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Distance_km":[5.2,14.8,3.5,22.0,10.4,6.8],
    "Fare_Rs":[110,420,55,780,290,170]
})
fig, axes = plt.subplots(1, 2, figsize=(12,5))
axes[0].scatter(df["Distance_km"], df["Fare_Rs"])
axes[0].set_title("Linear Axes")
axes[0].set_xlabel("Distance (km)")
axes[0].set_ylabel("Fare (Rs)")
axes[1].scatter(df["Distance_km"], df["Fare_Rs"])
axes[1].set_xscale("log")
axes[1].set_yscale("log")
axes[1].set_title("Log-Log Axes")
axes[1].set_xlabel("Distance (km)")
axes[1].set_ylabel("Fare (Rs)")
plt.tight_layout()
plt.show()
