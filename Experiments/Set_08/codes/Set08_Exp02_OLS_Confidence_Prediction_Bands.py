# SET 8 - EXPERIMENT 2
# Aim: Fit OLS regression of AC_Power_kW on Irradiance_W_m2 with statsmodels and
#      plot both the 95% confidence band and 95% prediction band using get_prediction().summary_frame().
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

df = pd.DataFrame({
    "Irradiance_W_m2": [820,760,540,610,880,690],
    "AC_Power_kW": [395,356,252,287,421,327]
})

X = sm.add_constant(df["Irradiance_W_m2"])
model = sm.OLS(df["AC_Power_kW"], X).fit()
print(model.summary())

x_grid = np.linspace(df["Irradiance_W_m2"].min(), df["Irradiance_W_m2"].max(), 100)
pred = model.get_prediction(sm.add_constant(x_grid)).summary_frame(alpha=0.05)

plt.figure(figsize=(8, 5))
plt.scatter(df["Irradiance_W_m2"], df["AC_Power_kW"], color="black", zorder=3, label="Observed")
plt.plot(x_grid, pred["mean"], color="tab:blue", label="OLS Fit")
plt.fill_between(x_grid, pred["mean_ci_lower"], pred["mean_ci_upper"],
                 color="tab:blue", alpha=0.3, label="95% Confidence Band")
plt.fill_between(x_grid, pred["obs_ci_lower"], pred["obs_ci_upper"],
                 color="tab:orange", alpha=0.18, label="95% Prediction Band")
plt.title("AC Power vs Irradiance (OLS with 95% Confidence & Prediction Bands)")
plt.xlabel("Irradiance (W/m²)")
plt.ylabel("AC Power (kW)")
plt.legend(loc="upper left")
plt.tight_layout()
plt.show()
