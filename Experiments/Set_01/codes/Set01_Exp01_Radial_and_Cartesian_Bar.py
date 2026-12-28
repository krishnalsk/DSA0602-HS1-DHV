# SET 1 - EXPERIMENT 1
# Aim: Plot Energy_kWh against Start_Hour as radial and Cartesian bar charts.
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.DataFrame({
    "Session_ID": ["E01","E02","E03","E04","E05","E06"],
    "Station_City": ["Chennai","Bengaluru","Chennai","Hyderabad","Bengaluru","Hyderabad"],
    "Start_Hour": [8,14,19,22,18,7],
    "Energy_kWh": [32.5,18.2,40.1,15.6,36.8,28.4]
})
df = df.sort_values("Start_Hour").reset_index(drop=True)
angles = np.linspace(0, 2*np.pi, len(df), endpoint=False)
width = 2*np.pi/len(df)

fig = plt.figure(figsize=(12, 5))
ax1 = fig.add_subplot(1, 2, 1, projection="polar")
ax1.bar(angles, df["Energy_kWh"], width=width, alpha=0.8)
ax1.set_xticks(angles)
ax1.set_xticklabels(df["Start_Hour"].astype(str))
ax1.set_title("Radial Energy by Start Hour")

ax2 = fig.add_subplot(1, 2, 2)
ax2.bar(df["Start_Hour"].astype(str), df["Energy_kWh"])
ax2.set_xlabel("Start Hour")
ax2.set_ylabel("Energy (kWh)")
ax2.set_title("Cartesian Bar Chart")
plt.tight_layout()
plt.show()
