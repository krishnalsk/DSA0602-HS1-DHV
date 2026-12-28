# Set 03 — Crop Yield Experiments

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib seaborn statsmodels
   ```
2. **Dataset**: [`datasets/Crop_Yield_Data.csv`](datasets/Crop_Yield_Data.csv) (6 farm observations across Indian states with rainfall, fertilizer, irrigation, and yield).
3. **Run in Python IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Rainfall vs Crop Yield (LOWESS)
- **Aim**: Scatter rainfall vs crop yield, styled by irrigation, and add a LOWESS smooth curve.
- **Code**: [`codes/Set03_Exp01_Rainfall_Yield_LOWESS.py`](codes/Set03_Exp01_Rainfall_Yield_LOWESS.py)
- **Run Command**:
  ```powershell
  python codes/Set03_Exp01_Rainfall_Yield_LOWESS.py
  ```
- **Output**:
  ![Experiment 1: Rainfall vs Crop Yield (LOWESS)](outputs/Set03_Exp01_Rainfall_Yield_LOWESS.png)

---

### Experiment 2: Fertilizer Dose-Response (OLS)
- **Aim**: Fit OLS regression of yield on fertilizer and plot a regression curve with 95% confidence band.
- **Code**: [`codes/Set03_Exp02_Fertilizer_OLS_Curve.py`](codes/Set03_Exp02_Fertilizer_OLS_Curve.py)
- **Run Command**:
  ```powershell
  python codes/Set03_Exp02_Fertilizer_OLS_Curve.py
  ```
- **Verified Console Output**:
  ```text
  OLS Regression Results                            
  ==============================================================================
  Dep. Variable:             Yield_t_ha   R-squared:                       0.842
  Model:                            OLS   Adj. R-squared:                  0.803
  Method:                 Least Squares   F-statistic:                     21.32
  Date:                Mon, 28 Dec 2026   Prob (F-statistic):            0.00990
  Time:                        22:03:28   Log-Likelihood:                -3.7232
  No. Observations:                   6   AIC:                             11.45
  Df Residuals:                       4   BIC:                             11.03
  Df Model:                           1                                         
  Covariance Type:            nonrobust                                         
  ====================================================================================
                         coef    std err          t      P>|t|      [0.025      0.975]
  ------------------------------------------------------------------------------------
  const               -1.2003      1.078     -1.114      0.328      -4.193       1.792
  Fertilizer_kg_ha     0.0336      0.007      4.618      0.010       0.013       0.054
  ==============================================================================
  Omnibus:                          nan   Durbin-Watson:                   3.117
  Prob(Omnibus):                    nan   Jarque-Bera (JB):                1.459
  Skew:                          -1.201   Prob(JB):                        0.482
  Kurtosis:                       3.253   Cond. No.                         710.
  ==============================================================================
  
  Notes:
  [1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
  ```
- **Output**:
  ![Experiment 2: Fertilizer Dose-Response (OLS)](outputs/Set03_Exp02_Fertilizer_OLS_Curve.png)

---

### Experiment 3: Irrigation vs Yield Boxplot
- **Aim**: Compare crop yield by irrigation status using a boxplot with group means.
- **Code**: [`codes/Set03_Exp03_Irrigation_Yield_Boxplot.py`](codes/Set03_Exp03_Irrigation_Yield_Boxplot.py)
- **Run Command**:
  ```powershell
  python codes/Set03_Exp03_Irrigation_Yield_Boxplot.py
  ```
- **Verified Console Output**:
  ```text
  Irrigation
  No     2.10
  Yes    4.45
  Name: Yield_t_ha, dtype: float64
  ```
- **Output**:
  ![Experiment 3: Irrigation vs Yield Boxplot](outputs/Set03_Exp03_Irrigation_Yield_Boxplot.png)

---
