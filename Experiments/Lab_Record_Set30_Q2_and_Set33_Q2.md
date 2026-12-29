# DSA0602 — Professional Lab Record
## Inverted Depth Axis & Median Quadrant Analysis: Set 30 (Q2) & Set 33 (Q2)

---

## Experiment 1 (Set 30 — Q2): Earthquake Magnitude vs. Inverted Depth Axis

### 1. Aim
To plot earthquake `Magnitude` against `Depth_km` from `Earthquake_Events.csv` with the depth y-axis inverted (`ax.invert_yaxis()`) so that deeper events appear lower, and to interpret the pattern.

### 2. Dataset
Source: [`Set_30/datasets/Earthquake_Events.csv`](Set_30/datasets/Earthquake_Events.csv)

| Event_ID | Region | Depth_km | Magnitude | Felt_Reports | Event_Date |
| :--- | :--- | :---: | :---: | :---: | :---: |
| EQ1 | Himalaya | 10 | 5.4 | 820 | 2025-01-12 |
| EQ6 | Turkey | 15 | 5.6 | 1900 | 2025-04-15 |
| EQ5 | Chile | 25 | 7.2 | 5100 | 2025-03-29 |
| EQ2 | Andaman | 35 | 6.1 | 150 | 2025-02-03 |
| EQ3 | Japan | 60 | 6.8 | 2400 | 2025-02-20 |
| EQ4 | Indonesia | 120 | 5.9 | 300 | 2025-03-08 |

### 3. Theory & Algorithm
- **Inverted Depth Axis**: In geophysical plots, depth increases downward below Earth's surface (`0 km` at the top). Calling `ax.invert_yaxis()` flips the vertical axis so shallow crustal quakes sit near the top and deep subduction-zone quakes sit near the bottom—matching physical intuition.

**Algorithm**:
1. Load `Event_ID`, `Region`, `Depth_km`, and `Magnitude` into a `pandas.DataFrame`.
2. Plot `ax.scatter(df["Magnitude"], df["Depth_km"])` and annotate each point with `Event_ID (Region)`.
3. Invert the y-axis with `ax.invert_yaxis()` (`0 km` at top, `135 km` at bottom) and display with `plt.show()`.

### 4. Source Code
File: [`Set_30/codes/Set30_Exp02_Magnitude_vs_Inverted_Depth.py`](Set_30/codes/Set30_Exp02_Magnitude_vs_Inverted_Depth.py)

```python
# SET 30 - EXPERIMENT 2
# Aim: Plot Magnitude against Depth_km with the depth axis inverted (ax.invert_yaxis())
#      so that deeper events appear lower, and interpret the pattern.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Event_ID": ["EQ1","EQ2","EQ3","EQ4","EQ5","EQ6"],
    "Region": ["Himalaya","Andaman","Japan","Indonesia","Chile","Turkey"],
    "Depth_km": [10,35,60,120,25,15],
    "Magnitude": [5.4,6.1,6.8,5.9,7.2,5.6]
})

fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(df["Magnitude"], df["Depth_km"], s=110, color="#E45756", edgecolor="black", zorder=3)
for _, row in df.iterrows():
    ax.annotate(f"{row['Event_ID']} ({row['Region']})",
                (row["Magnitude"], row["Depth_km"]),
                xytext=(7, 3), textcoords="offset points", fontsize=9)

ax.invert_yaxis()
ax.set_xlim(5.1, 7.7)
ax.set_ylim(135, 0)
ax.set_title("Earthquake Magnitude vs Depth (Inverted Depth Axis)")
ax.set_xlabel("Magnitude")
ax.set_ylabel("Depth (km) [Surface at Top]")
ax.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(df.sort_values("Depth_km").to_string(index=False))
```

### 5. Execution & Verified Output
**Command**:
```powershell
python Set_30/codes/Set30_Exp02_Magnitude_vs_Inverted_Depth.py
```

**Console Output**:
```text
Event_ID    Region  Depth_km  Magnitude
     EQ1  Himalaya        10        5.4
     EQ6    Turkey        15        5.6
     EQ5     Chile        25        7.2
     EQ2   Andaman        35        6.1
     EQ3     Japan        60        6.8
     EQ4 Indonesia       120        5.9
```

**Output Plot**:
![Earthquake Magnitude vs Inverted Depth](Set_30/outputs/Set30_Exp02_Magnitude_vs_Inverted_Depth.png)

### 6. Interpretation
- With `0 km` at the top, shallow events (`EQ1 Himalaya 10 km`, `EQ6 Turkey 15 km`) sit near the surface, while `EQ4 Indonesia` (`120 km`) sits at the bottom.
- The strongest earthquakes (`EQ5 Chile M7.2` at `25 km` and `EQ3 Japan M6.8` at `60 km`) occur at **shallow-to-intermediate depths**, producing the highest surface felt reports (`5,100` and `2,400`), whereas the deepest event (`EQ4`, `120 km`) has moderate magnitude (`M5.9`) and far fewer felt reports (`300`).

---

## Experiment 2 (Set 33 — Q2): Laptop Weight vs. Battery Life (Median Quadrants)

### 1. Aim
To plot `Weight_kg` against `Battery_hrs` from `Laptop_Specs_Prices.csv`, draw reference lines at the median of each variable, and identify the models in the **"light and long-lasting"** quadrant.

### 2. Dataset
Source: [`Set_33/datasets/Laptop_Specs_Prices.csv`](Set_33/datasets/Laptop_Specs_Prices.csv)

| Model_ID | Segment | Weight_kg | Battery_hrs | Price_Rs |
| :--- | :--- | :---: | :---: | :---: |
| LP1 | Budget | 1.7 | 7 | 38000 |
| LP2 | Mid | 1.6 | 9 | 56000 |
| LP3 | Mid | 2.1 | 6 | 72000 |
| LP4 | Premium | 2.3 | 5 | 135000 |
| LP5 | Premium | 1.3 | 15 | 115000 |
| LP6 | Budget | 1.8 | 6 | 32000 |

### 3. Theory & Algorithm
- **Median Reference Quadrants**: Using medians (`1.75 kg` for `Weight_kg`, `6.50 hrs` for `Battery_hrs`) divides the scatter plane into four robust quadrants unaffected by extreme outliers (`LP5`'s `15 hrs`). The top-left quadrant (`Weight_kg <= 1.75` and `Battery_hrs >= 6.50`) isolates **light and long-lasting** laptops.

**Algorithm**:
1. Compute `med_w = df["Weight_kg"].median()` and `med_b = df["Battery_hrs"].median()`.
2. Filter models satisfying `(Weight_kg <= med_w) & (Battery_hrs >= med_b)`.
3. Plot scatter points (highlighting the target quadrant in green), add `ax.axvline(med_w)` and `ax.axhline(med_b)`, annotate every model, and display with `plt.show()`.

### 4. Source Code
File: [`Set_33/codes/Set33_Exp02_Weight_Battery_Quadrants.py`](Set_33/codes/Set33_Exp02_Weight_Battery_Quadrants.py)

```python
# SET 33 - EXPERIMENT 2
# Aim: Plot Weight_kg against Battery_hrs, draw reference lines at the median
#      of each variable, and identify models in the "light and long-lasting" quadrant.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Model_ID": ["LP1","LP2","LP3","LP4","LP5","LP6"],
    "Segment": ["Budget","Mid","Mid","Premium","Premium","Budget"],
    "Weight_kg": [1.7,1.6,2.1,2.3,1.3,1.8],
    "Battery_hrs": [7,9,6,5,15,6]
})

med_w = df["Weight_kg"].median()
med_b = df["Battery_hrs"].median()
print(f"Median Weight_kg: {med_w:.2f} kg | Median Battery_hrs: {med_b:.2f} hrs")
quad = df[(df["Weight_kg"] <= med_w) & (df["Battery_hrs"] >= med_b)]
print("\nLight and Long-Lasting Quadrant Models:")
print(quad.to_string(index=False))

fig, ax = plt.subplots(figsize=(8.5, 5.5))
colors = ["#54A24B" if (r["Weight_kg"] <= med_w and r["Battery_hrs"] >= med_b) else "#4C78A8"
          for _, r in df.iterrows()]
ax.scatter(df["Weight_kg"], df["Battery_hrs"], s=120, c=colors, edgecolor="black", zorder=3)
for _, row in df.iterrows():
    ax.annotate(f"{row['Model_ID']} ({row['Segment']})",
                (row["Weight_kg"], row["Battery_hrs"]),
                xytext=(7, 4), textcoords="offset points", fontsize=9)

ax.axvline(med_w, color="red", linestyle="--", label=f"Median Weight ({med_w:.2f} kg)")
ax.axhline(med_b, color="purple", linestyle="--", label=f"Median Battery ({med_b:.1f} hrs)")
ax.text(1.22, 12.0, "Light & Long-Lasting\nQuadrant", color="#2E7D32", fontsize=9, fontweight="bold")
ax.set_xlim(1.18, 2.55)
ax.set_ylim(4, 16.5)
ax.set_title("Laptop Weight vs Battery Life (Median Quadrants)")
ax.set_xlabel("Weight (kg)")
ax.set_ylabel("Battery Life (hours)")
ax.legend(loc="upper right")
ax.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()
```

### 5. Execution & Verified Output
**Command**:
```powershell
python Set_33/codes/Set33_Exp02_Weight_Battery_Quadrants.py
```

**Console Output**:
```text
Median Weight_kg: 1.75 kg | Median Battery_hrs: 6.50 hrs

Light and Long-Lasting Quadrant Models:
Model_ID Segment  Weight_kg  Battery_hrs
     LP1  Budget        1.7            7
     LP2     Mid        1.6            9
     LP5 Premium        1.3           15
```

**Output Plot**:
![Laptop Weight vs Battery Quadrants](Set_33/outputs/Set33_Exp02_Weight_Battery_Quadrants.png)

### 6. Result & Quadrant Identification
- **Light & Long-Lasting Quadrant** (`Weight <= 1.75 kg` and `Battery >= 6.50 hrs`, top-left): **`LP5` (Premium, 1.3 kg, 15 hrs)**, **`LP2` (Mid, 1.6 kg, 9 hrs)**, and **`LP1` (Budget, 1.7 kg, 7 hrs)**.
- **Heavy & Short-Battery Quadrant** (bottom-right): `LP6` (`1.8 kg, 6 hrs`), `LP3` (`2.1 kg, 6 hrs`), and `LP4` (`2.3 kg, 5 hrs` workstation).
