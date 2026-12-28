# SET 1 - EXPERIMENT 3
# Aim: Calculate cost per kWh and plot city averages as a Cleveland dot plot.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Station_City": ["Chennai","Bengaluru","Chennai","Hyderabad","Bengaluru","Hyderabad"],
    "Energy_kWh": [32.5,18.2,40.1,15.6,36.8,28.4],
    "Cost_Rs": [520,260,640,230,590,455]
})
df["Cost_per_kWh"] = df["Cost_Rs"] / df["Energy_kWh"]
avg = df.groupby("Station_City")["Cost_per_kWh"].mean().sort_values(ascending=False)
print(df[["Station_City","Cost_per_kWh"]])
plt.figure(figsize=(8, 5))
plt.hlines(y=avg.index, xmin=0, xmax=avg.values, color="gray")
plt.plot(avg.values, avg.index, "o")
plt.xlabel("Average Cost (Rs/kWh)")
plt.title("Cleveland Dot Plot: Average Cost per kWh by City")
plt.tight_layout()
plt.show()
