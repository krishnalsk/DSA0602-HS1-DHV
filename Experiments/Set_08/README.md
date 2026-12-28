# Set 08 — Solar Power Plant Generation

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas numpy matplotlib seaborn statsmodels
   ```
2. **Dataset**: [`datasets/Solar_Plant_Generation.csv`](datasets/Solar_Plant_Generation.csv) (6 daily observations across `Plant_A` and `Plant_B` from `2025-04-01` to `2025-04-03`).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Inverter Efficiency Grouped Bar Chart
- **Aim**: Calculate inverter efficiency (`AC_Power_kW / DC_Power_kW * 100`) and draw a grouped bar chart of efficiency by `Date` and `Plant` with `seaborn.barplot(hue='Plant')`, commenting on any drop in efficiency.
- **Code**: [`codes/Set08_Exp01_Inverter_Efficiency_Bars.py`](codes/Set08_Exp01_Inverter_Efficiency_Bars.py)
- **Run Command**:
  ```powershell
  python codes/Set08_Exp01_Inverter_Efficiency_Bars.py
  ```
- **Verified Console Output**:
  ```text
           Date    Plant  DC_Power_kW  AC_Power_kW  Efficiency_pct
  0  2025-04-01  Plant_A          410          395           96.34
  1  2025-04-01  Plant_B          372          356           95.70
  2  2025-04-02  Plant_A          265          252           95.09
  3  2025-04-02  Plant_B          300          287           95.67
  4  2025-04-03  Plant_A          438          421           96.12
  5  2025-04-03  Plant_B          341          327           95.89
  ```
- **Efficiency Drop Commentary**:
  - `Plant_A` experiences a noticeable **1.25 percentage-point drop** on `2025-04-02` (from `96.34%` down to `95.09%`), coinciding with heavy cloud cover (`55%`) and lower irradiance (`540 W/m²`), where inverters typically operate below their peak-efficiency load point. Efficiency rebounds to `96.12%` on `2025-04-03`.
  - `Plant_B` remains steadier (`95.67%–95.89%`).
- **Output**:
  ![Inverter Efficiency by Date and Plant](outputs/Set08_Exp01_Inverter_Efficiency_Bars.png)

---

### Experiment 2: OLS Regression with 95% Confidence & Prediction Bands
- **Aim**: Fit an OLS regression of `AC_Power_kW` on `Irradiance_W_m2` with `statsmodels` and use `get_prediction().summary_frame()` to plot both the 95% confidence band and the 95% prediction band, explaining the difference between them.
- **Code**: [`codes/Set08_Exp02_OLS_Confidence_Prediction_Bands.py`](codes/Set08_Exp02_OLS_Confidence_Prediction_Bands.py)
- **Run Command**:
  ```powershell
  python codes/Set08_Exp02_OLS_Confidence_Prediction_Bands.py
  ```
- **Verified Console Output** (key metrics):
  ```text
  Dep. Variable:            AC_Power_kW   R-squared:                       0.998
  Model:                            OLS   Adj. R-squared:                  0.997
  F-statistic:                    1901.   Prob (F-statistic):           1.65e-06
  No. Observations:                   6
  const:                        -17.6826  (p = 0.100)
  Irradiance_W_m2:               0.4986   (p = 0.000)
  ```
  *(Note: `statsmodels` prints an expected `ValueWarning` because `omni_normtest` requires at least 8 observations and `n = 6`.)*
- **Difference Between Confidence Band and Prediction Band**:
  - **95% Confidence Band** (`mean_ci_lower` to `mean_ci_upper`): Narrower inner band representing uncertainty in estimating the **mean** `AC_Power_kW` at a given `Irradiance_W_m2` (i.e., where the true regression line lies).
  - **95% Prediction Band** (`obs_ci_lower` to `obs_ci_upper`): Wider outer band representing where a **single new individual observation** of `AC_Power_kW` is expected to fall 95% of the time; it accounts for both regression-line uncertainty and random observation-level error.
- **Output**:
  ![OLS Confidence and Prediction Bands](outputs/Set08_Exp02_OLS_Confidence_Prediction_Bands.png)

---

### Experiment 3: Module vs Ambient Temperature (Direct Line Labels)
- **Aim**: Plot `Module_Temp_C` and `Ambient_Temp_C` over the three days for each plant as a line chart, placing direct text labels at the line ends instead of a legend.
- **Code**: [`codes/Set08_Exp03_Module_Ambient_Temp_Direct_Labels.py`](codes/Set08_Exp03_Module_Ambient_Temp_Direct_Labels.py)
- **Run Command**:
  ```powershell
  python codes/Set08_Exp03_Module_Ambient_Temp_Direct_Labels.py
  ```
- **Verified Console Output**:
  ```text
        Date   Plant  Module_Temp_C  Ambient_Temp_C
  2025-04-01 Plant_A             48              34
  2025-04-01 Plant_B             45              33
  2025-04-02 Plant_A             39              30
  2025-04-02 Plant_B             41              31
  2025-04-03 Plant_A             51              35
  2025-04-03 Plant_B             44              32
  ```
- **Output**:
  ![Module and Ambient Temperature Direct Labels](outputs/Set08_Exp03_Module_Ambient_Temp_Direct_Labels.png)

---

### Experiment 4: Tableau Daily AC Power, Cloud Cover Scatter & Dashboard
- **Aim**: Import `Solar_Plant_Generation.csv` into Tableau, create a line chart of daily `AC_Power_kW` by `Plant` and a scatter plot of `Cloud_Cover_pct` against `AC_Power_kW`, add a `Plant` filter and a highlight action between the two charts, build a dashboard, and explain the effect of clouds.
- **Step-by-Step Tableau Instructions**:
  1. **Connect Data**: Open Tableau → **Text File** → select `datasets/Solar_Plant_Generation.csv`.
  2. **Sheet 1 — Daily AC Power by Plant (Line Chart)**:
     - Drag `Date` (exact date / Day) to **Columns** and `AC_Power_kW` to **Rows**.
     - Drag `Plant` to **Color** on the Marks card.
  3. **Sheet 2 — Cloud Cover vs AC Power (Scatter Plot)**:
     - Drag `Cloud_Cover_pct` to **Columns** and `AC_Power_kW` to **Rows**.
     - Drag `Plant` to **Color** and `Date` to **Detail** (so all 6 points are plotted individually).
  4. **Build Dashboard, Filter & Highlight Action**:
     - Create a **New Dashboard** and place both sheets together.
     - On Sheet 1, drag `Plant` to **Filters** → **Show Filter** → apply to **All Using This Data Source**.
     - Go to **Dashboard > Actions > Add Action > Highlight...**, set both sheets as Source and Target, and run on **Hover** or **Select** (by `Date` / `Plant`).
- **Effect of Clouds Commentary**:
  - `Cloud_Cover_pct` has a strong **negative relationship** with `AC_Power_kW`: on `2025-04-02`, when cloud cover spikes to `55%` at `Plant_A` (`40%` at `Plant_B`), `AC_Power_kW` drops sharply to `252 kW` (`287 kW`), compared to `421 kW` on clear-sky `2025-04-03` (`5%` cloud cover at `Plant_A`). Clouds directly attenuate incoming solar irradiance, reducing both DC and AC generation.
