# SET 33 - EXPERIMENT 1
# Aim: Min-max scale RAM_GB, Storage_GB, Weight_kg, Battery_hrs, and Price_Rs,
#      and draw a parallel coordinates plot coloured by Segment.
import pandas as pd
import matplotlib.pyplot as plt
from pandas.plotting import parallel_coordinates

df = pd.DataFrame({
    "Model_ID": ["LP1","LP2","LP3","LP4","LP5","LP6"],
    "Segment": ["Budget","Mid","Mid","Premium","Premium","Budget"],
    "RAM_GB": [8,16,16,32,16,8],
    "Storage_GB": [512,512,1024,1024,512,256],
    "Weight_kg": [1.7,1.6,2.1,2.3,1.3,1.8],
    "Battery_hrs": [7,9,6,5,15,6],
    "Price_Rs": [38000,56000,72000,135000,115000,32000]
})

cols = ["RAM_GB", "Storage_GB", "Weight_kg", "Battery_hrs", "Price_Rs"]
scaled = df.copy()
for c in cols:
    scaled[c] = (df[c] - df[c].min()) / (df[c].max() - df[c].min())

plt.figure(figsize=(10, 5))
parallel_coordinates(scaled[["Segment"] + cols], class_column="Segment",
                     color=["#4C78A8", "#F58518", "#E45756"], linewidth=2.2, alpha=0.85)
plt.title("Min-Max Scaled Laptop Specifications by Segment (Parallel Coordinates)")
plt.ylabel("Normalized Value (0 to 1)")
plt.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(scaled[["Model_ID", "Segment"] + cols].round(2).to_string(index=False))
