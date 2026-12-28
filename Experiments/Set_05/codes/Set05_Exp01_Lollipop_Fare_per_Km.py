# SET 5 - EXPERIMENT 1
# Aim: Calculate fare/km and lollipop chart average fare/km by vehicle type.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Vehicle_Type":["Auto","Sedan","Bike","SUV","Sedan","Auto"],
    "Distance_km":[5.2,14.8,3.5,22.0,10.4,6.8],
    "Fare_Rs":[110,420,55,780,290,170]
})
df["Fare_per_km"] = df["Fare_Rs"] / df["Distance_km"]
avg = df.groupby("Vehicle_Type")["Fare_per_km"].mean().sort_values(ascending=False)
plt.figure(figsize=(8,5))
plt.hlines(avg.index, 0, avg.values, color="gray")
plt.plot(avg.values, avg.index, "o")
plt.xlabel("Average Fare per km (Rs)")
plt.title("Lollipop Chart: Fare per km")
plt.tight_layout()
plt.show()
print(avg)
