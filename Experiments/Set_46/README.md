# Set 46 — Forest Fire Incidents

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas numpy matplotlib seaborn scipy
   ```
2. **Dataset**: [`datasets/Forest_Fire_Incidents.csv`](datasets/Forest_Fire_Incidents.csv) (6 forest fire incidents `FF1`–`FF6` across Indian states).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Q-Q Plots of `Area_Burned_ha` Before & After `log1p()`
- **Aim**: Draw Q-Q plots of `Area_Burned_ha` before and after a `numpy.log1p()` transformation with `scipy.stats.probplot()`, and comment on skewness and normality.
- **Code**: [`codes/Set46_Exp01_QQ_Plots_Log1p.py`](codes/Set46_Exp01_QQ_Plots_Log1p.py)
- **Run Command**:
  ```powershell
  python codes/Set46_Exp01_QQ_Plots_Log1p.py
  ```
- **Verified Console Output**:
  ```text
  Raw Area_Burned_ha skewness: 0.0439
  log1p(Area_Burned_ha) skewness: -0.5877
  ```
- **Skewness & Normality Interpretation**:
  - Raw `Area_Burned_ha` (`60` to `1,250 ha`) is already nearly symmetric (`skewness = 0.0439`) and tracks the diagonal Q-Q line closely.
  - Applying `np.log1p()` compresses the upper values (`820–1,250`) and stretches the small lower values (`60`, `120`), introducing a **negative (left) skew (`-0.5877`)**. Thus, for this 6-point sample, `log1p()` is unnecessary for normality.
- **Output**:
  ![Q-Q Plots Before and After log1p](outputs/Set46_Exp01_QQ_Plots_Log1p.png)

---

### Experiment 2: Scatterplot Matrix of Fire Risk Drivers (`pairplot kind='reg'`)
- **Aim**: Create a scatterplot matrix of `Temperature_C`, `Humidity_pct`, `Wind_kmh`, and `Fire_Weather_Index` with `seaborn.pairplot(kind='reg')`, and identify the strongest driver of fire risk.
- **Code**: [`codes/Set46_Exp02_Pairplot_Fire_Risk.py`](codes/Set46_Exp02_Pairplot_Fire_Risk.py)
- **Run Command**:
  ```powershell
  python codes/Set46_Exp02_Pairplot_Fire_Risk.py
  ```
- **Verified Console Output**:
  ```text
  Correlations with Fire_Weather_Index:
   Temperature_C    0.9149
  Humidity_pct    -0.9818
  Wind_kmh         0.9086
  ```
- **Strongest Driver**: **`Humidity_pct`** (`r = -0.9818`) is the strongest driver of `Fire_Weather_Index` (dry air at `12%–18%` humidity drives FWI up to `70–85`), closely followed by `Temperature_C` (`+0.9149`) and `Wind_kmh` (`+0.9086`).
- **Output**:
  ![Pairplot Fire Risk Drivers](outputs/Set46_Exp02_Pairplot_Fire_Risk.png)

---

### Experiment 3: Area Burned by Month (Calendar Order, Coloured by Season)
- **Aim**: Draw a bar chart of `Area_Burned_ha` by `Month` in calendar order (ordered `Categorical`), coloured by season, and describe the fire season.
- **Code**: [`codes/Set46_Exp03_Area_Burned_Calendar_Order.py`](codes/Set46_Exp03_Area_Burned_Calendar_Order.py)
- **Run Command**:
  ```powershell
  python codes/Set46_Exp03_Area_Burned_Calendar_Order.py
  ```
- **Verified Console Output**:
  ```text
  Month  Season  Area_Burned_ha
    Feb  Winter              60
    Mar  Summer             820
    Apr  Summer            1430
    May  Summer            1250
    Jun Monsoon             120
  ```
- **Fire Season Description**: The peak fire season spans **March–May (Summer)**, accounting for **3,500 ha (95.1%)** of the `3,680 ha` total burned area, peaking in **April (`1,430 ha`)** and **May (`1,250 ha`)** before dropping sharply in **June (`120 ha`)** with monsoon onset.
- **Output**:
  ![Area Burned Calendar Order](outputs/Set46_Exp03_Area_Burned_Calendar_Order.png)

---

### Experiment 4: Tableau State Map, Monthly Trend & Early-Warning Dashboard
- **Aim**: Import `Forest_Fire_Incidents.csv` into Tableau, create a filled map of `Area_Burned_ha` by `State`, a line chart by `Month`, and a `Fire_Weather_Index` slider, and suggest an early-warning threshold.
- **Step-by-Step Tableau Instructions**:
  1. Connect `datasets/Forest_Fire_Incidents.csv` (ensure `State` has Geographic Role: State/Province).
  2. **Sheet 1**: Filled map of `State` coloured by `SUM(Area_Burned_ha)` (`Oranges`/`Reds`).
  3. **Sheet 2**: Line chart of `Month` (sorted `Feb`–`Jun`) vs `SUM(Area_Burned_ha)`.
  4. **Dashboard & Slider**: Combine both sheets and add `Fire_Weather_Index` to **Filters** → **Show Filter** (range slider).
- **Early-Warning Threshold**: Set an early-warning alert at **`Fire_Weather_Index >= 60`** (or **`>= 65`**) — every incident above `60` (`FF1: 62`, `FF2: 70`, `FF6: 78`, `FF3: 85`) burned `450–1,250 ha`, whereas incidents at `35–40` burned only `60–120 ha`.
