# Set 01 — EV Charging Sessions Experiments

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib seaborn numpy
   ```
2. **Dataset**: [`datasets/EV_Charging_Sessions.csv`](datasets/EV_Charging_Sessions.csv) (6 EV charging sessions across Chennai, Bengaluru, and Hyderabad).
3. **Run in Python IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Radial and Cartesian Bar Charts
- **Aim**: Plot `Energy_kWh` against `Start_Hour` as radial (polar) and Cartesian bar charts.
- **Code**: [`codes/Set01_Exp01_Radial_and_Cartesian_Bar.py`](codes/Set01_Exp01_Radial_and_Cartesian_Bar.py)
- **Run Command**:
  ```powershell
  python codes/Set01_Exp01_Radial_and_Cartesian_Bar.py
  ```
- **Output**:
  ![Radial and Cartesian Bar Charts](outputs/Set01_Exp01_Radial_and_Cartesian_Bar.png)

---

### Experiment 2: Violin and Strip Plot
- **Aim**: Compare charging duration (`Duration_min`) by `Charger_Type` (`Fast` vs `Slow`) using violin and strip plots, and print group medians.
- **Code**: [`codes/Set01_Exp02_Violin_and_Stripplot.py`](codes/Set01_Exp02_Violin_and_Stripplot.py)
- **Run Command**:
  ```powershell
  python codes/Set01_Exp02_Violin_and_Stripplot.py
  ```
- **Verified Console Output**:
  ```text
  Charger_Type
  Fast     47.5
  Slow    135.0
  Name: Duration_min, dtype: float64
  ```
- **Output**:
  ![Violin and Strip Plot](outputs/Set01_Exp02_Violin_and_Stripplot.png)

---

### Experiment 3: Cost per kWh — Cleveland Dot Plot
- **Aim**: Calculate `Cost_per_kWh` (`Cost_Rs / Energy_kWh`) and plot city averages as a Cleveland dot plot.
- **Code**: [`codes/Set01_Exp03_Cost_per_kWh_Cleveland_Dot.py`](codes/Set01_Exp03_Cost_per_kWh_Cleveland_Dot.py)
- **Run Command**:
  ```powershell
  python codes/Set01_Exp03_Cost_per_kWh_Cleveland_Dot.py
  ```
- **Verified Console Output**:
  ```text
    Station_City  Cost_per_kWh
  0      Chennai     16.000000
  1    Bengaluru     14.285714
  2      Chennai     15.960100
  3    Hyderabad     14.743590
  4    Bengaluru     16.032609
  5    Hyderabad     16.021127
  ```
- **Output**:
  ![Cleveland Dot Plot](outputs/Set01_Exp03_Cost_per_kWh_Cleveland_Dot.png)
