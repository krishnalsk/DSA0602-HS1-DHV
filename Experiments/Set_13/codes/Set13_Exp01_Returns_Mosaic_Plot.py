# SET 13 - EXPERIMENT 1
# Aim: Draw a mosaic plot of Category against Returned using statsmodels mosaic().
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.graphics.mosaicplot import mosaic

df = pd.DataFrame({
    "Category": ["Fashion","Electronics","Fashion","Home","Electronics","Beauty"],
    "Returned": ["Yes","No","Yes","No","Yes","No"]
})

fig, ax = plt.subplots(figsize=(8.5, 5.5))
mosaic(df, ["Category", "Returned"], ax=ax, title="Product Returns by Category (Mosaic Plot)")
plt.tight_layout()
plt.show()

print(pd.crosstab(df["Category"], df["Returned"], margins=True))
