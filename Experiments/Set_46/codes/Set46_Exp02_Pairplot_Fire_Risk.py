# SET 46 - EXPERIMENT 2
# Aim: Create a scatterplot matrix of Temperature_C, Humidity_pct, Wind_kmh, and
#      Fire_Weather_Index with seaborn.pairplot(kind='reg').
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Temperature_C": [34,36,41,30,33,39],
    "Humidity_pct": [22,18,12,30,28,15],
    "Wind_kmh": [18,15,20,12,10,22],
    "Fire_Weather_Index": [62,70,85,40,35,78]
})

corr = df.corr()["Fire_Weather_Index"].drop("Fire_Weather_Index")
print("Correlations with Fire_Weather_Index:\n", corr.round(4))

g = sns.pairplot(df, kind="reg", diag_kind="hist", height=2.2)
g.fig.suptitle("Forest Fire Drivers Scatterplot Matrix (pairplot kind='reg')", y=1.02)
plt.show()
