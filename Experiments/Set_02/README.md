# Set 02 — Air Quality Index Experiments

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib seaborn
   ```
2. **Dataset**: [`datasets/Air_Quality_Index.csv`](datasets/Air_Quality_Index.csv) (6 air quality monitoring readings across Delhi, Mumbai, and Kolkata).
3. **Run in Python IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Grouped Pollutant Bars
- **Aim**: Melt pollutant columns (`PM2_5`, `PM10`, `NO2`) and plot grouped bars with a `60 µg/m³` reference line.
- **Code**: [`codes/Set02_Exp01_Grouped_Pollutant_Bars.py`](codes/Set02_Exp01_Grouped_Pollutant_Bars.py)
- **Run Command**:
  ```powershell
  python codes/Set02_Exp01_Grouped_Pollutant_Bars.py
  ```
- **Verified Console Output**:
  ```text
  Station Pollutant  Level
  0   Anand Vihar     PM2_5    245
  2        Bandra     PM2_5     98
  4    Ballygunge     PM2_5    160
  6   Anand Vihar      PM10    410
  7      RK Puram      PM10     95
  8        Bandra      PM10    180
  10   Ballygunge      PM10    260
  11     Jadavpur      PM10     80
  12  Anand Vihar       NO2     68
  ```
- **Output**:
  ![Experiment 1: Grouped Pollutant Bars](outputs/Set02_Exp01_Grouped_Pollutant_Bars.png)

---

### Experiment 2: Pollutant Heatmap
- **Aim**: Create a `Station x Pollutant` heatmap using the `viridis` colormap.
- **Code**: [`codes/Set02_Exp02_Pollutant_Heatmap.py`](codes/Set02_Exp02_Pollutant_Heatmap.py)
- **Run Command**:
  ```powershell
  python codes/Set02_Exp02_Pollutant_Heatmap.py
  ```
- **Output**:
  ![Experiment 2: Pollutant Heatmap](outputs/Set02_Exp02_Pollutant_Heatmap.png)

---

### Experiment 3: Ordered AQI Categories
- **Aim**: Count ordered AQI categories (`Good` to `Severe`) and display severity with a `Reds` palette.
- **Code**: [`codes/Set02_Exp03_Ordered_AQI_Categories.py`](codes/Set02_Exp03_Ordered_AQI_Categories.py)
- **Run Command**:
  ```powershell
  python codes/Set02_Exp03_Ordered_AQI_Categories.py
  ```
- **Verified Console Output**:
  ```text
  Month  AQI_Category
  3   Aug          Good
  1   Jul  Satisfactory
  5   Jun  Satisfactory
  2   Dec          Poor
  4   Jan     Very Poor
  0   Nov        Severe
  ```
- **Output**:
  ![Experiment 3: Ordered AQI Categories](outputs/Set02_Exp03_Ordered_AQI_Categories.png)

---
