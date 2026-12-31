# SET 14 - EXPERIMENT 1
# Aim: Plot Packets against Bytes_KB on log10 axes with seaborn.scatterplot(hue='Attack_Type').
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Log_ID": ["L01","L02","L03","L04","L05","L06"],
    "Attack_Type": ["DDoS","Phishing","Malware","Brute Force","SQL Injection","DDoS"],
    "Packets": [52000,120,3400,8800,450,47000],
    "Bytes_KB": [8200,45,980,620,150,7600]
})

plt.figure(figsize=(8.5, 5.5))
sns.scatterplot(data=df, x="Packets", y="Bytes_KB", hue="Attack_Type", s=120, edgecolor="black")
for _, r in df.iterrows():
    plt.annotate(r["Log_ID"], (r["Packets"], r["Bytes_KB"]), xytext=(6, 4), textcoords="offset points", fontsize=8.5)
plt.xscale("log")
plt.yscale("log")
plt.title("Network Traffic: Packets vs Bytes_KB (Log10 Axes)")
plt.xlabel("Packets (log10 scale)")
plt.ylabel("Bytes (KB, log10 scale)")
plt.grid(True, which="both", linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(df[["Log_ID", "Attack_Type", "Packets", "Bytes_KB"]].to_string(index=False))
