# SET 6 - EXPERIMENT 1
# Aim: Create a quarterly pandas time series of Txn_Volume_Mn and decompose it
#      with statsmodels seasonal_decompose(period=4), plotting trend, seasonal, and residual.
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

df = pd.DataFrame({
    "Quarter": ["Q1","Q2","Q3","Q4","Q1","Q2","Q3","Q4","Q1","Q2","Q3","Q4"],
    "Year": [2022,2022,2022,2022,2023,2023,2023,2023,2024,2024,2024,2024],
    "Txn_Volume_Mn": [15000,17000,19500,22000,24000,27000,30500,34000,36500,40000,44500,49000]
})

dates = pd.PeriodIndex(df["Year"].astype(str) + df["Quarter"], freq="Q").to_timestamp()
ts = pd.Series(df["Txn_Volume_Mn"].values, index=dates, name="Txn_Volume_Mn")

result = seasonal_decompose(ts, model="additive", period=4)

fig = result.plot()
fig.set_size_inches(10, 8)
fig.suptitle("Quarterly UPI Transaction Volume Decomposition (period=4)", y=1.02)
plt.tight_layout()
plt.show()

summary = pd.DataFrame({
    "Observed": result.observed,
    "Trend": result.trend,
    "Seasonal": result.seasonal,
    "Residual": result.resid
})
print(summary.round(2))
