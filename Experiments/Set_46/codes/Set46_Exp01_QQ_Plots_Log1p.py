# SET 46 - EXPERIMENT 1
# Aim: Draw Q-Q plots of Area_Burned_ha before and after a numpy.log1p()
#      transformation with scipy.stats.probplot(), and comment on skewness/normality.
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import probplot, skew

area = np.array([450, 820, 1250, 120, 60, 980], dtype=float)
log_area = np.log1p(area)

print(f"Raw Area_Burned_ha skewness: {skew(area):.4f}")
print(f"log1p(Area_Burned_ha) skewness: {skew(log_area):.4f}")

fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))
probplot(area, dist="norm", plot=axes[0])
axes[0].set_title("Q-Q Plot: Raw Area_Burned_ha")
probplot(log_area, dist="norm", plot=axes[1])
axes[1].set_title("Q-Q Plot: log1p(Area_Burned_ha)")
plt.tight_layout()
plt.show()
