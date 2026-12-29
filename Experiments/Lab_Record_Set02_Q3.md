# DSA0602 — Professional Lab Record
## Ordered Categorical Encoding & Severity Palette: Set 2 (Q3)

---

## Experiment (Set 2 — Q3): Ordered AQI Categories Count Bar Chart (`'Reds'` Palette)

### 1. Aim
To convert `AQI_Category` in `Air_Quality_Index.csv` into an **ordered `pandas.Categorical`** (`Good < Satisfactory < Poor < Very Poor < Severe`) and draw a count bar chart using seaborn's sequential **`'Reds'`** palette.

### 2. Dataset
Source: [`Set_02/datasets/Air_Quality_Index.csv`](Set_02/datasets/Air_Quality_Index.csv)

| City | Station | Month | PM2_5 | PM10 | NO2 | AQI_Category |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Delhi | Anand Vihar | Nov | 245 | 410 | 68 | Severe |
| Delhi | RK Puram | Jul | 42 | 95 | 30 | Satisfactory |
| Mumbai | Bandra | Dec | 98 | 180 | 45 | Poor |
| Mumbai | Colaba | Aug | 28 | 60 | 22 | Good |
| Kolkata | Ballygunge | Jan | 160 | 260 | 55 | Very Poor |
| Kolkata | Jadavpur | Jun | 35 | 80 | 25 | Satisfactory |

### 3. Theory & Algorithm
- **Ordered Categorical**: By default, pandas/seaborn sorts string categories alphabetically (`Good, Poor, Satisfactory, Severe, Very Poor`), which breaks severity order. Defining `pd.Categorical(..., categories=order, ordered=True)` preserves domain order in both sorting and plotting.
- **Sequential `'Reds'` Palette**: Because `AQI_Category` is ordinal (increasing health risk), a sequential single-hue palette (`'Reds'`) maps higher severity to darker, more intense red—intuitively signaling worsening air quality.

**Algorithm**:
1. Define the severity order: `["Good", "Satisfactory", "Poor", "Very Poor", "Severe"]`.
2. Convert `df["AQI_Category"]` using `pd.Categorical(..., categories=order, ordered=True)`.
3. Compute category counts with `.value_counts().reindex(order, fill_value=0)`.
4. Plot with `sns.barplot(..., hue="AQI_Category", palette="Reds", legend=False)`.
5. Print the severity-sorted table and display the figure.

### 4. Source Code
File: [`Set_02/codes/Set02_Exp03_Ordered_AQI_Categories.py`](Set_02/codes/Set02_Exp03_Ordered_AQI_Categories.py)

```python
# SET 2 - EXPERIMENT 3
# Aim: Count ordered AQI categories and display severity with a Reds palette.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

categories = ["Severe","Satisfactory","Poor","Good","Very Poor","Satisfactory"]
order = ["Good","Satisfactory","Poor","Very Poor","Severe"]
df = pd.DataFrame({"AQI_Category": categories, "Month":["Nov","Jul","Dec","Aug","Jan","Jun"]})
df["AQI_Category"] = pd.Categorical(df["AQI_Category"], categories=order, ordered=True)
counts = df["AQI_Category"].value_counts().reindex(order, fill_value=0).reset_index()
counts.columns = ["AQI_Category","Count"]
plt.figure(figsize=(8, 5))
sns.barplot(data=counts, x="AQI_Category", y="Count", hue="AQI_Category",
            palette="Reds", legend=False)
plt.title("Number of Readings by AQI Category")
plt.xlabel("AQI Category (in severity order)")
plt.ylabel("Count")
plt.tight_layout()
plt.show()
print(df[["Month","AQI_Category"]].sort_values("AQI_Category"))
```

### 5. Execution & Verified Output
**Command**:
```powershell
python Set_02/codes/Set02_Exp03_Ordered_AQI_Categories.py
```

**Console Output**:
```text
  Month  AQI_Category
3   Aug          Good
1   Jul  Satisfactory
5   Jun  Satisfactory
2   Dec          Poor
4   Jan     Very Poor
0   Nov        Severe
```

**Output Plot**:
![Number of Readings by AQI Category](Set_02/outputs/Set02_Exp03_Ordered_AQI_Categories.png)

### 6. Result & Interpretation
- Converting `AQI_Category` to an ordered `Categorical` ensures both `.sort_values()` and the x-axis follow true severity (`Good` → `Severe`) instead of alphabetical order.
- `Satisfactory` is the most frequent category (**2** readings: `Jul`, `Jun` during monsoon), while `Good`, `Poor`, `Very Poor`, and `Severe` each appear **once**, with winter months (`Nov`, `Dec`, `Jan`) driving the worst pollution (`Poor` to `Severe`).
- The sequential `'Reds'` palette reinforces ordinal severity visually, progressing from pale pink (`Good`) to deep crimson (`Severe`).
