# SET 3 - EXPERIMENT 2
# Aim: Fit OLS yield on fertilizer and plot a regression curve with 95% confidence band.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

df = pd.DataFrame({
    "Fertilizer_kg_ha":[180,150,120,90,170,160],
    "Yield_t_ha":[4.8,4.1,1.9,2.3,4.5,4.4]
})
X = sm.add_constant(df["Fertilizer_kg_ha"])
model = sm.OLS(df["Yield_t_ha"], X).fit()
print(model.summary())
plt.figure(figsize=(8, 5))
sns.regplot(data=df, x="Fertilizer_kg_ha", y="Yield_t_ha", ci=95)
plt.title("Fertilizer Dose–Response (OLS)")
plt.tight_layout()
plt.show()
