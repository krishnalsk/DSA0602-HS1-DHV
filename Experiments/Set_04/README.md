# Set 04 — Food Delivery Orders Experiments

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib numpy
   ```
2. **Dataset**: [`datasets/Food_Delivery_Orders.csv`](datasets/Food_Delivery_Orders.csv) (6 food delivery orders across Chennai, Pune, and Delhi).
3. **Run in Python IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Delivery-Time Histograms (Bin Widths 5, 10, 15)
- **Aim**: Show delivery-time histograms with bin widths 5, 10, and 15 minutes.
- **Code**: [`codes/Set04_Exp01_Histograms_BinWidths.py`](codes/Set04_Exp01_Histograms_BinWidths.py)
- **Run Command**:
  ```powershell
  python codes/Set04_Exp01_Histograms_BinWidths.py
  ```
- **Output**:
  ![Experiment 1: Delivery-Time Histograms (Bin Widths 5, 10, 15)](outputs/Set04_Exp01_Histograms_BinWidths.png)

---

### Experiment 2: Bubble Chart & Regression
- **Aim**: Plot a bubble chart of distance vs delivery time, sized by order value, coloured by rating, with linear regression.
- **Code**: [`codes/Set04_Exp02_Bubble_Chart_Regression.py`](codes/Set04_Exp02_Bubble_Chart_Regression.py)
- **Run Command**:
  ```powershell
  python codes/Set04_Exp02_Bubble_Chart_Regression.py
  ```
- **Verified Console Output**:
  ```text
  Regression slope: 5.338
  ```
- **Output**:
  ![Experiment 2: Bubble Chart & Regression](outputs/Set04_Exp02_Bubble_Chart_Regression.png)

---

### Experiment 3: Stacked Preparation & Travel Time
- **Aim**: Calculate road travel time (`Delivery_Time_min - Prep_Time_min`) and show preparation/travel time as stacked bars.
- **Code**: [`codes/Set04_Exp03_Stacked_Prep_Travel_Time.py`](codes/Set04_Exp03_Stacked_Prep_Travel_Time.py)
- **Run Command**:
  ```powershell
  python codes/Set04_Exp03_Stacked_Prep_Travel_Time.py
  ```
- **Verified Console Output**:
  ```text
  Prep_Time_min  Delivery_Time_min  Travel_Time_min
  Order_ID                                                   
  O04                  15                 52               37
  O02                  18                 45               27
  O06                  22                 47               25
  O03                  20                 38               18
  O01                  12                 28               16
  O05                  10                 22               12
  ```
- **Output**:
  ![Experiment 3: Stacked Preparation & Travel Time](outputs/Set04_Exp03_Stacked_Prep_Travel_Time.png)

---
