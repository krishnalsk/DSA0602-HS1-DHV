# SET 9 - EXPERIMENT 1
# Aim: Convert Timestamp with pandas.to_datetime(), plot CO2_ppm over time,
#      and overlay a 3-point moving average using rolling(window=3).mean().
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

df = pd.DataFrame({
    "Timestamp": [
        "2025-05-01 08:00", "2025-05-01 12:00", "2025-05-01 18:00",
        "2025-05-01 22:00", "2025-05-02 08:00", "2025-05-02 12:00"
    ],
    "CO2_ppm": [620, 480, 750, 910, 680, 450]
})
df["Timestamp"] = pd.to_datetime(df["Timestamp"])
df["CO2_MA3"] = df["CO2_ppm"].rolling(window=3).mean()

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(df["Timestamp"], df["CO2_ppm"], marker="o", linestyle="-", color="tab:blue", label="Raw CO2 (ppm)")
ax.plot(df["Timestamp"], df["CO2_MA3"], marker="s", linestyle="--", color="tab:red", linewidth=2, label="3-Point Moving Avg")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d %H:%M"))
plt.xticks(rotation=30, ha="right")
ax.set_title("CO2 Concentration Over Time with 3-Point Moving Average")
ax.set_xlabel("Timestamp")
ax.set_ylabel("CO2 (ppm)")
ax.legend()
ax.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(df.round(2).to_string(index=False))
