# DSA0602 — Professional Lab Record
## Comparative Visualization Analysis: Set 1 (Q1) & Set 5 (Q2)

---

## Experiment 1 (Set 1 — Q1): Radial vs. Cartesian Bar Chart for EV Charging Energy

### 1. Aim
To visualize electric vehicle charging energy (`Energy_kWh`) against session start hour (`Start_Hour`) using both a **radial (polar) bar chart** and a **Cartesian bar chart**, and to evaluate which representation communicates the data more clearly.

### 2. Dataset
Source: [`Set_01/datasets/EV_Charging_Sessions.csv`](Set_01/datasets/EV_Charging_Sessions.csv)

| Session_ID | Station_City | Start_Hour | Energy_kWh |
| :--- | :--- | :---: | :---: |
| E06 | Hyderabad | 7 | 28.4 |
| E01 | Chennai | 8 | 32.5 |
| E02 | Bengaluru | 14 | 18.2 |
| E05 | Bengaluru | 18 | 36.8 |
| E03 | Chennai | 19 | 40.1 |
| E04 | Hyderabad | 22 | 15.6 |

### 3. Theory & Algorithm
- **Radial (Polar) Bar Chart**: Maps categories onto angular sectors ($\theta_i = \frac{2\pi i}{N}$) around a circle and encodes magnitude as radial distance from the origin. Useful for cyclic phenomena (e.g., 24-hour clocks), but introduces area distortion because wedge area grows quadratically with radius ($A \propto r^2$).
- **Cartesian Bar Chart**: Plots categories along a horizontal axis and encodes magnitude as bar height from a shared flat baseline ($y = 0$). Enables fast, accurate length comparisons.

**Algorithm**:
1. Load the 6 EV charging records into a `pandas.DataFrame` and sort chronologically by `Start_Hour`.
2. Compute $N = 6$ equally spaced angles in $[0, 2\pi)$ and sector width $\frac{2\pi}{N}$ using `numpy.linspace`.
3. Create a 1×2 figure:
   - Left subplot (`projection="polar"`): Plot radial bars of `Energy_kWh` labeled by `Start_Hour`.
   - Right subplot (Cartesian): Plot vertical bars of `Energy_kWh` against `Start_Hour`.
4. Apply `plt.tight_layout()` and display with `plt.show()`.

### 4. Source Code
File: [`Set_01/codes/Set01_Exp01_Radial_and_Cartesian_Bar.py`](Set_01/codes/Set01_Exp01_Radial_and_Cartesian_Bar.py)

```python
# SET 1 - EXPERIMENT 1
# Aim: Plot Energy_kWh against Start_Hour as radial and Cartesian bar charts.
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.DataFrame({
    "Session_ID": ["E01","E02","E03","E04","E05","E06"],
    "Station_City": ["Chennai","Bengaluru","Chennai","Hyderabad","Bengaluru","Hyderabad"],
    "Start_Hour": [8,14,19,22,18,7],
    "Energy_kWh": [32.5,18.2,40.1,15.6,36.8,28.4]
})
df = df.sort_values("Start_Hour").reset_index(drop=True)
angles = np.linspace(0, 2*np.pi, len(df), endpoint=False)
width = 2*np.pi/len(df)

fig = plt.figure(figsize=(12, 5))
ax1 = fig.add_subplot(1, 2, 1, projection="polar")
ax1.bar(angles, df["Energy_kWh"], width=width, alpha=0.8)
ax1.set_xticks(angles)
ax1.set_xticklabels(df["Start_Hour"].astype(str))
ax1.set_title("Radial Energy by Start Hour")

ax2 = fig.add_subplot(1, 2, 2)
ax2.bar(df["Start_Hour"].astype(str), df["Energy_kWh"])
ax2.set_xlabel("Start Hour")
ax2.set_ylabel("Energy (kWh)")
ax2.set_title("Cartesian Bar Chart")
plt.tight_layout()
plt.show()
```

### 5. Execution & Verified Output
**Command**:
```powershell
python Set_01/codes/Set01_Exp01_Radial_and_Cartesian_Bar.py
```

**Output Plot**:
![Radial vs Cartesian Bar Chart](Set_01/outputs/Set01_Exp01_Radial_and_Cartesian_Bar.png)

### 6. Result & Comparison — Which View Is Clearer and Why?
- **Clearer View**: The **Cartesian bar chart** is significantly clearer.
- **Why**:
  1. **Common Flat Baseline**: Humans judge vertical bar heights from a shared horizontal baseline (`y = 0`) with much higher precision than radial lengths around a circle.
  2. **No Area Distortion**: In the radial chart, outer wedges (`18h: 36.8 kWh`, `19h: 40.1 kWh`) fan out and cover a disproportionately larger visual area than inner wedges (`14h: 18.2 kWh`, `22h: 15.6 kWh`), exaggerating differences.
  3. **Direct Value Reading**: Horizontal grid alignment makes it effortless to see that `19h` (`40.1 kWh`) is the peak and `22h` (`15.6 kWh`) is the lowest.

---

## Experiment 2 (Set 5 — Q2): Linear vs. Logarithmic Axes for Ride-Hailing Distance & Fare

### 1. Aim
To compare the relationship between trip distance (`Distance_km`) and trip fare (`Fare_Rs`) on **linear axes** versus **log–log axes**, and to determine which scale communicates the relationship more clearly.

### 2. Dataset
Source: [`Set_05/datasets/Ride_Hailing_Trips.csv`](Set_05/datasets/Ride_Hailing_Trips.csv)

| Trip_ID | Vehicle_Type | Distance_km | Fare_Rs | Surge_Multiplier |
| :--- | :--- | :---: | :---: | :---: |
| T03 | Bike | 3.5 | 55 | 1.0 |
| T01 | Auto | 5.2 | 110 | 1.0 |
| T06 | Auto | 6.8 | 170 | 1.5 |
| T05 | Sedan | 10.4 | 290 | 1.2 |
| T02 | Sedan | 14.8 | 420 | 1.6 |
| T04 | SUV | 22.0 | 780 | 1.8 |

### 3. Theory & Algorithm
- **Linear Axes**: Equal distances along each axis represent equal additive increments (e.g., `+5 km`, `+100 Rs`). Best when values span a modest range and readers care about absolute differences.
- **Log–Log Axes**: Equal distances represent equal multiplicative ratios (e.g., `×2`, `×10`). Best when data spans multiple orders of magnitude or when testing a power-law relationship ($y = a x^b$, which appears linear on log–log axes with slope $b$).

**Algorithm**:
1. Load `Distance_km` and `Fare_Rs` into a `pandas.DataFrame`.
2. Create a 1×2 subplot grid (`figsize=(12, 5)`):
   - Left subplot (`axes[0]`): Scatter plot on default linear x and y scales.
   - Right subplot (`axes[1]`): Scatter plot with `set_xscale("log")` and `set_yscale("log")`.
3. Label both axes, apply `plt.tight_layout()`, and display with `plt.show()`.

### 4. Source Code
File: [`Set_05/codes/Set05_Exp02_Linear_and_Log_Axes.py`](Set_05/codes/Set05_Exp02_Linear_and_Log_Axes.py)

```python
# SET 5 - EXPERIMENT 2
# Aim: Compare distance-fare relationship on linear and logarithmic axes.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Distance_km":[5.2,14.8,3.5,22.0,10.4,6.8],
    "Fare_Rs":[110,420,55,780,290,170]
})
fig, axes = plt.subplots(1, 2, figsize=(12,5))
axes[0].scatter(df["Distance_km"], df["Fare_Rs"])
axes[0].set_title("Linear Axes")
axes[0].set_xlabel("Distance (km)")
axes[0].set_ylabel("Fare (Rs)")
axes[1].scatter(df["Distance_km"], df["Fare_Rs"])
axes[1].set_xscale("log")
axes[1].set_yscale("log")
axes[1].set_title("Log-Log Axes")
axes[1].set_xlabel("Distance (km)")
axes[1].set_ylabel("Fare (Rs)")
plt.tight_layout()
plt.show()
```

### 5. Execution & Verified Output
**Command**:
```powershell
python Set_05/codes/Set05_Exp02_Linear_and_Log_Axes.py
```

**Output Plot**:
![Linear vs Log-Log Axes](Set_05/outputs/Set05_Exp02_Linear_and_Log_Axes.png)

### 6. Result & Comparison — Which View Is Clearer and Why?
- **Clearer View**: The **Linear Axes** view is clearer for this dataset.
- **Why**:
  1. **Narrow Data Span**: `Distance_km` (`3.5` to `22.0 km`) and `Fare_Rs` (`55` to `780 Rs`) each span roughly one order of magnitude, so there is no extreme skew or clustering near zero that requires logarithmic compression.
  2. **Intuitive Absolute Differences**: On linear axes, readers immediately see the real-world rupee cost per kilometer and notice the slight upward curve at `22.0 km` (`Rs 780`, amplified by `SUV` pricing and `1.8×` surge).
  3. **Cognitive Ease**: Log–log axes straighten the relationship into an approximate power law, which is useful for estimating elasticity, but non-uniform tick spacing makes exact fares harder to read for everyday operational interpretation.
