# Set 25 — Logistics Shipment Tracking

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib seaborn plotly kaleido
   ```
2. **Dataset**: [`datasets/Logistics_Shipments.csv`](datasets/Logistics_Shipments.csv) (6 shipments `SH1`–`SH6` across `Rail`, `Road`, and `Air`).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Sankey Diagram (`Origin_Hub -> Mode -> Destination`)
- **Aim**: Build a Sankey diagram with `plotly.graph_objects.Sankey` showing shipment weight flowing from `Origin_Hub` to `Mode` to `Destination`, and identify the busiest corridor.
- **Code**: [`codes/Set25_Exp01_Sankey_Origin_Mode_Dest.py`](codes/Set25_Exp01_Sankey_Origin_Mode_Dest.py)
- **Run Command**:
  ```powershell
  python codes/Set25_Exp01_Sankey_Origin_Mode_Dest.py
  ```
- **Verified Console Output**:
  ```text
  Corridor Weights (kg):
  Shipment_ID Origin_Hub Mode Destination  Weight_kg
          SH5     Mumbai Rail       Delhi       1500
          SH1    Chennai Rail       Delhi       1200
          SH6      Delhi Road     Chennai        950
          SH2     Mumbai Road     Kolkata        800
          SH3    Chennai Road   Bengaluru        450
          SH4      Delhi  Air    Guwahati        150
  ```
- **Busiest Corridor**: **`Mumbai -> Rail -> Delhi`** (`1,500 kg`), followed by **`Chennai -> Rail -> Delhi`** (`1,200 kg`) — making `Delhi` the largest inbound destination (`2,700 kg` via `Rail`).
- **Output**:
  ![Sankey Diagram](outputs/Set25_Exp01_Sankey_Origin_Mode_Dest.png)

---

### Experiment 2: Distance vs. Transit Days (`hue='Mode'`, `style='On_Time'`)
- **Aim**: Plot `Distance_km` against `Transit_Days` with `seaborn.scatterplot(hue='Mode', style='On_Time')` and interpret the speed of each mode.
- **Code**: [`codes/Set25_Exp02_Distance_Transit_Scatter.py`](codes/Set25_Exp02_Distance_Transit_Scatter.py)
- **Run Command**:
  ```powershell
  python codes/Set25_Exp02_Distance_Transit_Scatter.py
  ```
- **Verified Console Output**:
  ```text
  Shipment_ID Mode  Distance_km  Transit_Days On_Time  Speed_km_day
          SH1 Rail         2180             4     Yes         545.0
          SH2 Road         1960             6      No         326.7
          SH3 Road          350             1     Yes         350.0
          SH4  Air         1900             1     Yes        1900.0
          SH5 Rail         1400             3     Yes         466.7
          SH6 Road         2180             7      No         311.4
  ```
- **Speed Interpretation**: **Air** is fastest (`1,900 km/day`, `1` day for `1,900 km`); **Rail** averages `467–545 km/day` (`3–4` days for `1,400–2,180 km`, all on time); **Road** is slowest (`311–350 km/day`), meeting deadlines only on short hauls (`SH3: 350 km`) and running late on long hauls (`SH2`, `SH6`).
- **Output**:
  ![Distance vs Transit Days](outputs/Set25_Exp02_Distance_Transit_Scatter.png)

---

### Experiment 3: 100% Stacked Bar Chart of On-Time Status by Mode
- **Aim**: Use `pandas.crosstab(normalize='index')` to draw a 100% stacked bar chart of `On_Time` status by `Mode`, label the on-time percentage, and recommend the most reliable mode.
- **Code**: [`codes/Set25_Exp03_OnTime_100pct_Stacked.py`](codes/Set25_Exp03_OnTime_100pct_Stacked.py)
- **Run Command**:
  ```powershell
  python codes/Set25_Exp03_OnTime_100pct_Stacked.py
  ```
- **Verified Console Output**:
  ```text
  On_Time     Yes     No
  Mode                  
  Air      100.00   0.00
  Rail     100.00   0.00
  Road      33.33  66.67
  ```
- **Recommendation**: **Rail** and **Air** both achieve **100.0% on-time delivery** (vs only **33.3%** for Road); **Rail** is recommended for heavy long-haul freight (`1,200–1,500 kg`), while **Air** is best for urgent light cargo (`150 kg`).
- **Output**:
  ![On-Time 100% Stacked](outputs/Set25_Exp03_OnTime_100pct_Stacked.png)

---

### Experiment 4: Tableau Destination Map, Transit Bar Chart & Dashboard
- **Aim**: Import `Logistics_Shipments.csv` into Tableau, create a symbol map of destinations with size showing total `Weight_kg`, a bar chart of average `Transit_Days` by `Mode`, and an `Origin_Hub` filter, and explain delivery performance.
- **Delivery Performance Summary**: Long-haul `Road` routes (`Mumbai->Kolkata`, `Delhi->Chennai`) drive `100%` of late shipments (`6–7` transit days), whereas `Rail` and `Air` maintain zero delays across `1,400–2,180 km` corridors.
