# SET 30 - EXPERIMENT 3
# Aim: Calculate energy released by each event (10^(1.5 * Magnitude + 4.8) joules)
#      and plot it on a log scale.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Event_ID": ["EQ1","EQ2","EQ3","EQ4","EQ5","EQ6"],
    "Region": ["Himalaya","Andaman","Japan","Indonesia","Chile","Turkey"],
    "Magnitude": [5.4,6.1,6.8,5.9,7.2,5.6]
})
df["Energy_J"] = 10 ** (1.5 * df["Magnitude"] + 4.8)
df = df.sort_values("Magnitude")
print(df.to_string(index=False))

fig, ax = plt.subplots(figsize=(8.5, 5))
ax.bar(df["Event_ID"] + " (M" + df["Magnitude"].astype(str) + ")", df["Energy_J"],
       color="#4C78A8", edgecolor="black")
ax.set_yscale("log")
ax.set_title("Earthquake Energy Released (Log Scale)")
ax.set_xlabel("Event (Magnitude)")
ax.set_ylabel("Energy Released (Joules, log scale)")
ax.grid(axis="y", which="both", linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()
