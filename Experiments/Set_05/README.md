# Set 05 — Ride-Hailing Trips Experiments

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib
   ```
2. **Dataset**: [`datasets/Ride_Hailing_Trips.csv`](datasets/Ride_Hailing_Trips.csv) (6 ride-hailing trips across Auto, Sedan, Bike, and SUV).
3. **Run in Python IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Lollipop Chart — Fare per km
- **Aim**: Calculate `Fare_per_km` and plot average fare/km by vehicle type as a lollipop chart.
- **Code**: [`codes/Set05_Exp01_Lollipop_Fare_per_Km.py`](codes/Set05_Exp01_Lollipop_Fare_per_Km.py)
- **Run Command**:
  ```powershell
  python codes/Set05_Exp01_Lollipop_Fare_per_Km.py
  ```
- **Verified Console Output**:
  ```text
  Vehicle_Type
  SUV      35.454545
  Sedan    28.131497
  Auto     23.076923
  Bike     15.714286
  Name: Fare_per_km, dtype: float64
  ```
- **Output**:
  ![Experiment 1: Lollipop Chart — Fare per km](outputs/Set05_Exp01_Lollipop_Fare_per_Km.png)

---

### Experiment 2: Linear vs Log-Log Axes
- **Aim**: Compare the distance-fare relationship on linear and logarithmic axes.
- **Code**: [`codes/Set05_Exp02_Linear_and_Log_Axes.py`](codes/Set05_Exp02_Linear_and_Log_Axes.py)
- **Run Command**:
  ```powershell
  python codes/Set05_Exp02_Linear_and_Log_Axes.py
  ```
- **Output**:
  ![Experiment 2: Linear vs Log-Log Axes](outputs/Set05_Exp02_Linear_and_Log_Axes.png)

---

### Experiment 3: Surge Multiplier by Pickup Hour
- **Aim**: Plot surge multiplier by pickup hour (sorted chronologically), highlight surge > 1.4, and annotate the maximum.
- **Code**: [`codes/Set05_Exp03_Surge_by_Pickup_Hour.py`](codes/Set05_Exp03_Surge_by_Pickup_Hour.py)
- **Run Command**:
  ```powershell
  python codes/Set05_Exp03_Surge_by_Pickup_Hour.py
  ```
- **Output**:
  ![Experiment 3: Surge Multiplier by Pickup Hour](outputs/Set05_Exp03_Surge_by_Pickup_Hour.png)

---
