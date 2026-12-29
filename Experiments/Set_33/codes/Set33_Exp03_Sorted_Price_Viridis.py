# SET 33 - EXPERIMENT 3
# Aim: Draw a sorted bar chart of Price_Rs with value labels (ax.bar_label()),
#      coloured by Processor using the 'viridis' palette.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Model_ID": ["LP1","LP2","LP3","LP4","LP5","LP6"],
    "Processor": ["i3","Ryzen 5","i5","i7","ARM","Ryzen 3"],
    "Price_Rs": [38000,56000,72000,135000,115000,32000]
}).sort_values("Price_Rs", ascending=False).reset_index(drop=True)

print(df.to_string(index=False))

fig, ax = plt.subplots(figsize=(9, 5))
sns.barplot(data=df, x="Model_ID", y="Price_Rs", hue="Processor",
            palette="viridis", dodge=False, ax=ax)
for container in ax.containers:
    ax.bar_label(container, fmt="%.0f", padding=3, fontsize=9)
ax.set_ylim(0, 152000)
ax.set_title("Laptop Price Sorted Descending (Coloured by Processor, Viridis)")
ax.set_xlabel("Model ID")
ax.set_ylabel("Price (Rs)")
ax.legend(title="Processor", loc="upper right")
plt.tight_layout()
plt.show()
