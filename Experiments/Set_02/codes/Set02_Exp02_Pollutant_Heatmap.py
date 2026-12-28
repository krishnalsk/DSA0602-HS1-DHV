# SET 2 - EXPERIMENT 2
# Aim: Create a Station x Pollutant heatmap using the viridis colormap.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Station":["Anand Vihar","RK Puram","Bandra","Colaba","Ballygunge","Jadavpur"],
    "PM2_5":[245,42,98,28,160,35],
    "PM10":[410,95,180,60,260,80],
    "NO2":[68,30,45,22,55,25]
}).set_index("Station")
plt.figure(figsize=(8, 5))
sns.heatmap(df, annot=True, cmap="viridis", fmt="g")
plt.title("Pollutant Heatmap (Station × Pollutant)")
plt.tight_layout()
plt.show()
# Sequential viridis represents increasing magnitude consistently;
# rainbow/jet has uneven perceptual changes that can mislead comparisons.
