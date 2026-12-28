# Set 06 — Digital Payment (UPI) Growth Analysis

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib statsmodels
   ```
2. **Dataset**: [`datasets/UPI_Transactions_Quarterly.csv`](datasets/UPI_Transactions_Quarterly.csv) (12 quarterly observations from `2022 Q1` to `2024 Q4`).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Quarterly Time Series & Seasonal Decomposition
- **Aim**: Create a quarterly pandas time series of `Txn_Volume_Mn` and decompose it with `statsmodels` `seasonal_decompose(period=4)`. Plot the trend, seasonal, and residual components and describe each one.
- **Code**: [`codes/Set06_Exp01_Seasonal_Decomposition.py`](codes/Set06_Exp01_Seasonal_Decomposition.py)
- **Run Command**:
  ```powershell
  python codes/Set06_Exp01_Seasonal_Decomposition.py
  ```
- **Verified Console Output**:
  ```text
              Observed    Trend  Seasonal  Residual
  2022-01-01   15000.0      NaN   -320.31       NaN
  2022-04-01   17000.0      NaN   -320.31       NaN
  2022-07-01   19500.0  19500.0    210.94   -210.94
  2022-10-01   22000.0  21875.0    429.69   -304.69
  2023-01-01   24000.0  24500.0   -320.31   -179.69
  2023-04-01   27000.0  27375.0   -320.31    -54.69
  2023-07-01   30500.0  30437.5    210.94   -148.44
  2023-10-01   34000.0  33625.0    429.69    -54.69
  2024-01-01   36500.0  37000.0   -320.31   -179.69
  2024-04-01   40000.0  40625.0   -320.31   -304.69
  2024-07-01   44500.0      NaN    210.94       NaN
  2024-10-01   49000.0      NaN    429.69       NaN
  ```
- **Component Description**:
  - **Trend**: Shows a steady, strong upward trajectory from `19,500 Mn` (`2022 Q3`) to `40,625 Mn` (`2024 Q2`), reflecting continuous UPI adoption.
  - **Seasonal**: Exhibits a repeating 4-quarter cycle where **Q1 and Q2** sit below the trend (`-320.31 Mn`) and **Q3 and Q4** rise above the trend (`+210.94 Mn` in Q3, peaking at `+429.69 Mn` in Q4 due to festive-season spending).
  - **Residual**: Remains small (`-304.69` to `-54.69 Mn`, under ~1.5% of total volume), indicating that the trend + seasonal model captures almost all variation in the series.
- **Output**:
  ![Quarterly UPI Transaction Volume Decomposition](outputs/Set06_Exp01_Seasonal_Decomposition.png)

---

### Experiment 2: Linear vs Log Axes & Quarter-on-Quarter Growth
- **Aim**: Plot `Txn_Volume_Mn` on a linear axis and on a log axis side by side, calculate quarter-on-quarter growth (%) with `pct_change()`, and state whether the growth looks exponential.
- **Code**: [`codes/Set06_Exp02_Linear_Log_QoQ_Growth.py`](codes/Set06_Exp02_Linear_Log_QoQ_Growth.py)
- **Run Command**:
  ```powershell
  python codes/Set06_Exp02_Linear_Log_QoQ_Growth.py
  ```
- **Verified Console Output**:
  ```text
       Period  Txn_Volume_Mn  QoQ_Growth_pct
  0   2022-Q1          15000             NaN
  1   2022-Q2          17000           13.33
  2   2022-Q3          19500           14.71
  3   2022-Q4          22000           12.82
  4   2023-Q1          24000            9.09
  5   2023-Q2          27000           12.50
  6   2023-Q3          30500           12.96
  7   2023-Q4          34000           11.48
  8   2024-Q1          36500            7.35
  9   2024-Q2          40000            9.59
  10  2024-Q3          44500           11.25
  11  2024-Q4          49000           10.11

  Average QoQ Growth (%): 11.38
  ```
- **Interpretation**:
  - The **linear plot** curves slightly upward as absolute quarterly increments grow (from `+2,000 Mn` early on to `+4,500 Mn` in late 2024).
  - The **log-scale plot** forms a nearly straight line, and `pct_change()` stays consistently around **~9%–14.7%** (mean **11.38% QoQ**), confirming **near-exponential (compounding) growth** with mild maturation in 2024 (`7.35%–11.25%`).
- **Output**:
  ![Linear vs Log Axes](outputs/Set06_Exp02_Linear_Log_QoQ_Growth.png)

---

### Experiment 3: 100% Stacked Area Chart (P2P vs P2M Share)
- **Aim**: Draw a 100% stacked area chart of `P2P_Share_pct` and `P2M_Share_pct` across quarters using `plt.stackplot()`, and interpret the shift from person-to-person to merchant payments.
- **Code**: [`codes/Set06_Exp03_P2P_P2M_Stacked_Area.py`](codes/Set06_Exp03_P2P_P2M_Stacked_Area.py)
- **Run Command**:
  ```powershell
  python codes/Set06_Exp03_P2P_P2M_Stacked_Area.py
  ```
- **Verified Console Output**:
  ```text
       Period  P2P_Share_pct  P2M_Share_pct
  0   2022-Q1             58             42
  1   2022-Q2             56             44
  2   2022-Q3             54             46
  3   2022-Q4             52             48
  4   2023-Q1             50             50
  5   2023-Q2             48             52
  6   2023-Q3             46             54
  7   2023-Q4             44             56
  8   2024-Q1             43             57
  9   2024-Q2             42             58
  10  2024-Q3             41             59
  11  2024-Q4             40             60
  ```
- **Interpretation**:
  - In **2022 Q1**, Person-to-Person (`P2P`) dominated at **58%** vs **42%** for Person-to-Merchant (`P2M`).
  - Both reached parity (**50% / 50%**) in **2023 Q1**, after which `P2M` overtook `P2P` and climbed steadily to **60%** by **2024 Q4** (`P2P` down to **40%**). This reflects widespread QR-code merchant adoption and everyday retail digital payments overtaking casual peer transfers.
- **Output**:
  ![P2P vs P2M Stacked Area Chart](outputs/Set06_Exp03_P2P_P2M_Stacked_Area.png)

---

### Experiment 4: Tableau Dual-Axis Chart, Forecasting & Dashboard
- **Aim**: Import `UPI_Transactions_Quarterly.csv` into Tableau, create a dual-axis chart (`Txn_Volume_Mn` as bars, `Txn_Value_Rs_Cr` as a line) per quarter, forecast the next 4 quarters, add a `Year` filter, and build a dashboard.
- **Step-by-Step Tableau Instructions**:
  1. **Connect Data**: Open Tableau → **Text File** → select `datasets/UPI_Transactions_Quarterly.csv`.
  2. **Create Date / Quarter Field**: Combine `Year` and `Quarter` into a continuous quarterly date (e.g., `DATEPARSE("yyyy-'Q'q", STR([Year]) + "-" + [Quarter])` or place `Year` + `Quarter` on **Columns** as continuous Quarter).
  3. **Build Dual-Axis Chart**:
     - Drag `Txn_Volume_Mn` to **Rows** and set Marks type to **Bar**.
     - Drag `Txn_Value_Rs_Cr` to **Rows** beside it, right-click → **Dual Axis**, and set its Marks type to **Line** (do not synchronize axes since units differ: Million vs Rs Crore).
  4. **Add Forecast (Next 4 Quarters)**:
     - Switch to the **Analytics** pane → drag **Forecast** onto the view.
     - Right-click the forecast → **Forecast > Forecast Options** → set **Forecast length** to **Exactly 4 quarters** (`2025 Q1` – `2025 Q4`) with trend + seasonal model.
  5. **Add Year Filter & Dashboard**:
     - Drag `Year` to **Filters** and right-click → **Show Filter**.
     - Create a **New Dashboard**, drag the dual-axis sheet onto the canvas, ensure the `Year` filter card is visible, and add a title/caption.
- **Forecast Commentary**:
  - Both `Txn_Volume_Mn` and `Txn_Value_Rs_Cr` exhibit strong upward trends with Q4 seasonal peaks, so Tableau's exponential smoothing forecast projects continued quarterly growth through `2025 Q1–Q4` (volume crossing ~53,000–65,000 Mn and value exceeding ~70–80 lakh Rs Cr by `2025 Q4`), with wider prediction intervals in later quarters due to compounding uncertainty.
