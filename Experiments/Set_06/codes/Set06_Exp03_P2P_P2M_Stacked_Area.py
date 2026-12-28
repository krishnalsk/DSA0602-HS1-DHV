# SET 6 - EXPERIMENT 3
# Aim: Draw a 100% stacked area chart of P2P_Share_pct and P2M_Share_pct
#      across quarters using plt.stackplot().
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Quarter": ["Q1","Q2","Q3","Q4","Q1","Q2","Q3","Q4","Q1","Q2","Q3","Q4"],
    "Year": [2022,2022,2022,2022,2023,2023,2023,2023,2024,2024,2024,2024],
    "P2P_Share_pct": [58,56,54,52,50,48,46,44,43,42,41,40],
    "P2M_Share_pct": [42,44,46,48,50,52,54,56,57,58,59,60]
})
df["Period"] = df["Year"].astype(str) + "-" + df["Quarter"]

plt.figure(figsize=(10, 5))
plt.stackplot(
    df["Period"],
    df["P2P_Share_pct"],
    df["P2M_Share_pct"],
    labels=["P2P Share (%)", "P2M Share (%)"],
    colors=["#4C78A8", "#F58518"],
    alpha=0.85
)
plt.ylim(0, 100)
plt.xticks(rotation=45, ha="right")
plt.xlabel("Quarter")
plt.ylabel("Share (%)")
plt.title("UPI Payment Mix: P2P vs P2M Share (2022 Q1 - 2024 Q4)")
plt.legend(loc="upper right")
plt.tight_layout()
plt.show()

print(df[["Period", "P2P_Share_pct", "P2M_Share_pct"]])
