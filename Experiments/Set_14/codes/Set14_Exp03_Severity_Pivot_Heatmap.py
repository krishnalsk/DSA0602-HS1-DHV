# SET 14 - EXPERIMENT 3
# Aim: Reshape with pandas.pivot_table() and create a Severity heatmap for
#      Attack_Type x Target_Server with the 'Reds' colormap and annotated values.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Attack_Type": ["DDoS","Phishing","Malware","Brute Force","SQL Injection","DDoS"],
    "Target_Server": ["Web","Mail","Database","Auth","Database","Web"],
    "Severity": [5,3,4,3,4,5]
})

piv = df.pivot_table(index="Attack_Type", columns="Target_Server", values="Severity", aggfunc="max")
print("Severity Pivot Table:\n", piv)

plt.figure(figsize=(8, 5))
sns.heatmap(piv, annot=True, fmt="g", cmap="Reds", linewidths=0.5, vmin=1, vmax=5)
plt.title("Max Attack Severity (Attack Type x Target Server)")
plt.tight_layout()
plt.show()
