# DSA0602 — Professional Lab Record
## Multi-Dimensional Bubble Chart & Visual Scale Analysis: Set 4 (Q2)

---

## Experiment (Set 4 — Q2): Delivery Distance vs. Time Bubble Chart (`Order_Value_Rs` Size & `Rating` Colour Bar)

### 1. Aim
To visualize `Distance_km` against `Delivery_Time_min` from `Food_Delivery_Orders.csv` as a **bubble chart** with marker size encoding `Order_Value_Rs`, a sequential `'viridis'` colour bar encoding `Rating`, and a linear regression trend line, and to explain each visual scale.

### 2. Dataset
Source: [`Set_04/datasets/Food_Delivery_Orders.csv`](Set_04/datasets/Food_Delivery_Orders.csv)

| Order_ID | City | Cuisine | Distance_km | Prep_Time_min | Delivery_Time_min | Order_Value_Rs | Rating |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| O01 | Chennai | South Indian | 3.2 | 12 | 28 | 340 | 4.6 |
| O02 | Pune | Chinese | 6.5 | 18 | 45 | 520 | 3.9 |
| O03 | Chennai | Biryani | 4.8 | 20 | 38 | 610 | 4.3 |
| O04 | Delhi | North Indian | 8.1 | 15 | 52 | 480 | 3.5 |
| O05 | Pune | Pizza | 2.4 | 10 | 22 | 690 | 4.8 |
| O06 | Delhi | Biryani | 5.6 | 22 | 47 | 560 | 4.0 |

### 3. Theory & Algorithm
- **Bubble Chart (4-Variable Encoding)**: Extends a 2D scatter plot (`x`, `y`) by mapping a third continuous variable to marker **area** (`s`) and a fourth continuous variable to **colour** (`c`) via a continuous colour bar (`plt.colorbar()`).
- **Perceptual Scales**:
  - **Position (`x`, `y`)**: Highest-precision visual channel for showing the linear relationship between `Distance_km` and `Delivery_Time_min`.
  - **Area (`s = Order_Value_Rs`)**: Matplotlib's `s` parameter scales marker area in points², keeping larger orders (`Rs 690`) visually prominent over smaller orders (`Rs 340`).
  - **Sequential Colour (`cmap="viridis"`, `c = Rating`)**: Perceptually uniform sequential colormap from dark purple (`3.5`) to bright yellow (`4.8`), preserving legibility in both colour and greyscale.

**Algorithm**:
1. Load `Distance_km`, `Delivery_Time_min`, `Order_Value_Rs`, and `Rating` into a `pandas.DataFrame`.
2. Plot `plt.scatter(..., s=df["Order_Value_Rs"], c=df["Rating"], cmap="viridis", alpha=0.75)` and attach `plt.colorbar(sc, label="Rating")`.
3. Fit a 1st-degree polynomial (`np.polyfit(..., 1)`) and overlay the regression line.
4. Print the regression slope and display the figure.

### 4. Source Code
File: [`Set_04/codes/Set04_Exp02_Bubble_Chart_Regression.py`](Set_04/codes/Set04_Exp02_Bubble_Chart_Regression.py)

```python
# SET 4 - EXPERIMENT 2
# Aim: Bubble chart distance vs delivery time, size by order value, colour by rating.
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.DataFrame({
    "Distance_km":[3.2,6.5,4.8,8.1,2.4,5.6],
    "Delivery_Time_min":[28,45,38,52,22,47],
    "Order_Value_Rs":[340,520,610,480,690,560],
    "Rating":[4.6,3.9,4.3,3.5,4.8,4.0]
})
plt.figure(figsize=(8, 5))
sc = plt.scatter(df["Distance_km"], df["Delivery_Time_min"],
                 s=df["Order_Value_Rs"], c=df["Rating"], cmap="viridis", alpha=0.75)
plt.colorbar(sc, label="Rating")
m, b = np.polyfit(df["Distance_km"], df["Delivery_Time_min"], 1)
x = np.linspace(df["Distance_km"].min(), df["Distance_km"].max(), 100)
plt.plot(x, m*x+b, color="red", label="Regression")
plt.xlabel("Distance (km)")
plt.ylabel("Delivery Time (min)")
plt.title("Delivery Distance vs Time")
plt.legend()
plt.tight_layout()
plt.show()
print("Regression slope:", round(m, 3))
```

### 5. Execution & Verified Output
**Command**:
```powershell
python Set_04/codes/Set04_Exp02_Bubble_Chart_Regression.py
```

**Console Output**:
```text
Regression slope: 5.338
```

**Output Plot**:
![Delivery Distance vs Time Bubble Chart](Set_04/outputs/Set04_Exp02_Bubble_Chart_Regression.png)

### 6. Explanation of Each Scale & Key Findings
- **X-Axis (`Distance_km`)**: Linear scale from `2.4 km` to `8.1 km`, encoding trip distance.
- **Y-Axis (`Delivery_Time_min`)**: Linear scale from `22 min` to `52 min`, encoding total delivery duration. The regression slope of **`5.338 min/km`** shows that each additional kilometer adds ~5.34 minutes to delivery time.
- **Size Scale (`s = Order_Value_Rs`)**: Marker area is proportional to order value (`Rs 340` smallest at `O01` to `Rs 690` largest at `O05`), showing that high-value orders (`O05: Rs 690`, `O03: Rs 610`) occur at short-to-medium distances rather than long hauls.
- **Colour Bar (`Rating`, `'viridis'`)**: Continuous sequential scale from `3.5` (dark purple, longest `8.1 km` / `52 min` delivery `O04`) to `4.8` (bright yellow, fastest `2.4 km` / `22 min` delivery `O05`), clearly highlighting that **longer delivery times strongly degrade customer ratings**.
