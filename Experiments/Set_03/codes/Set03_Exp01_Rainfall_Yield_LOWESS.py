# SET 3 - EXPERIMENT 1
# Aim: Scatter rainfall vs crop yield, styled by irrigation and add LOWESS.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.nonparametric.smoothers_lowess import lowess

df = pd.DataFrame({
    "Crop":["Wheat","Rice","Cotton","Ragi","Wheat","Rice"],
    "Rainfall_mm":[450,980,620,700,520,1050],
    "Yield_t_ha":[4.8,4.1,1.9,2.3,4.5,4.4],
    "Irrigation":["Yes","Yes","No","No","Yes","Yes"]
})
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Rainfall_mm", y="Yield_t_ha", hue="Crop", style="Irrigation", s=100)
smooth = lowess(df["Yield_t_ha"], df["Rainfall_mm"], frac=0.8, return_sorted=True)
plt.plot(smooth[:,0], smooth[:,1], color="black", linestyle="--", label="LOWESS")
plt.title("Rainfall and Crop Yield")
plt.tight_layout()
plt.show()
