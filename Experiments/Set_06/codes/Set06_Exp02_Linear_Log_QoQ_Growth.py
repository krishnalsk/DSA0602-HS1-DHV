# SET 6 - EXPERIMENT 2
# Aim: Plot Txn_Volume_Mn on linear and log axes side by side, and calculate
#      quarter-on-quarter growth (%) using pct_change().
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Quarter": ["Q1","Q2","Q3","Q4","Q1","Q2","Q3","Q4","Q1","Q2","Q3","Q4"],
    "Year": [2022,2022,2022,2022,2023,2023,2023,2023,2024,2024,2024,2024],
    "Txn_Volume_Mn": [15000,17000,19500,22000,24000,27000,30500,34000,36500,40000,44500,49000]
})
df["Period"] = df["Year"].astype(str) + "-" + df["Quarter"]
df["QoQ_Growth_pct"] = (df["Txn_Volume_Mn"].pct_change() * 100).round(2)

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

axes[0].plot(df["Period"], df["Txn_Volume_Mn"], marker="o", color="tab:blue")
axes[0].set_title("Txn_Volume_Mn (Linear Axis)")
axes[0].set_xlabel("Quarter")
axes[0].set_ylabel("Transaction Volume (Million)")
axes[0].tick_params(axis="x", rotation=45)
axes[0].grid(True, linestyle="--", alpha=0.4)

axes[1].plot(df["Period"], df["Txn_Volume_Mn"], marker="o", color="tab:orange")
axes[1].set_yscale("log")
axes[1].set_title("Txn_Volume_Mn (Log Axis)")
axes[1].set_xlabel("Quarter")
axes[1].set_ylabel("Transaction Volume (Million, log scale)")
axes[1].tick_params(axis="x", rotation=45)
axes[1].grid(True, which="both", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()

print(df[["Period", "Txn_Volume_Mn", "QoQ_Growth_pct"]])
print("\nAverage QoQ Growth (%):", round(df["QoQ_Growth_pct"].mean(), 2))
