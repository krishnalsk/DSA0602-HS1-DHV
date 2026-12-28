# Set 09 — Smart Home IoT Sensor Monitoring

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib seaborn
   ```
2. **Dataset**: [`datasets/Smart_Home_Sensors.csv`](datasets/Smart_Home_Sensors.csv) (6 IoT sensor readings across `Living`, `Bedroom`, and `Kitchen` on `2025-05-01` and `2025-05-02`).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: CO₂ Time Series & 3-Point Moving Average
- **Aim**: Convert `Timestamp` with `pandas.to_datetime()`, plot `CO2_ppm` over time, and overlay a 3-point moving average using `rolling(window=3).mean()`.
- **Code**: [`codes/Set09_Exp01_CO2_Moving_Average.py`](codes/Set09_Exp01_CO2_Moving_Average.py)
- **Run Command**:
  ```powershell
  python codes/Set09_Exp01_CO2_Moving_Average.py
  ```
- **Verified Console Output**:
  ```text
            Timestamp  CO2_ppm  CO2_MA3
  2025-05-01 08:00:00      620      NaN
  2025-05-01 12:00:00      480      NaN
  2025-05-01 18:00:00      750   616.67
  2025-05-01 22:00:00      910   713.33
  2025-05-02 08:00:00      680   780.00
  2025-05-02 12:00:00      450   680.00
  ```
- **Output**:
  ![CO2 Concentration Over Time with 3-Point Moving Average](outputs/Set09_Exp01_CO2_Moving_Average.png)

---

### Experiment 2: Mean Temperature by Occupancy (±1 SD Error Bars)
- **Aim**: Draw a bar chart of mean `Temperature_C` for occupied and unoccupied readings with error bars showing ±1 standard deviation (`plt.bar` with `yerr`), and interpret the effect of occupancy.
- **Code**: [`codes/Set09_Exp02_Temp_Occupancy_ErrorBars.py`](codes/Set09_Exp02_Temp_Occupancy_ErrorBars.py)
- **Run Command**:
  ```powershell
  python codes/Set09_Exp02_Temp_Occupancy_ErrorBars.py
  ```
- **Verified Console Output**:
  ```text
                   mean   std
  Status                     
  Unoccupied (0)  30.55  0.64
  Occupied (1)    28.02  1.05
  ```
- **Occupancy Effect Interpretation**:
  - Occupied readings have a **lower mean temperature (`28.02°C`, SD `1.05°C`)** than unoccupied readings (`30.55°C`, SD `0.64°C`).
  - This reflects smart-home climate control (AC/fan cooling active while residents are present, and cooling turned off during unoccupied midday `12:00` hours when ambient heat peaks).
- **Output**:
  ![Mean Temperature by Occupancy](outputs/Set09_Exp02_Temp_Occupancy_ErrorBars.png)

---

### Experiment 3: Light vs CO₂ Scatter (Colorblind Palette)
- **Aim**: Create a scatter plot of `Light_Lux` against `CO2_ppm` coloured by `Occupancy` with seaborn's `'colorblind'` palette, and justify the palette choice for readers with colour-vision deficiency.
- **Code**: [`codes/Set09_Exp03_Light_CO2_Colorblind.py`](codes/Set09_Exp03_Light_CO2_Colorblind.py)
- **Run Command**:
  ```powershell
  python codes/Set09_Exp03_Light_CO2_Colorblind.py
  ```
- **Verified Console Output**:
  ```text
     Room  Light_Lux  CO2_ppm  Occupancy
   Living        340      620          1
   Living        820      480          0
  Bedroom        150      750          1
  Bedroom         20      910          1
  Kitchen        410      680          1
  Kitchen        760      450          0
  ```
- **Palette Justification**:
  - Seaborn's `'colorblind'` palette (based on Okabe–Ito colours: high-contrast blue vs orange/amber) avoids red–green pairings that confuse readers with **deuteranopia** or **protanopia** (the most common forms of colour-vision deficiency).
  - Pairing distinct marker shapes (`style="Occupancy_Status"`: circles vs crosses) further ensures the two classes remain unambiguously separable even in greyscale or severe colour-vision deficiency.
- **Output**:
  ![Light vs CO2 by Occupancy](outputs/Set09_Exp03_Light_CO2_Colorblind.png)

---

### Experiment 4: Tableau Highlight Table, Humidity Line Chart & Dashboard
- **Aim**: Import `Smart_Home_Sensors.csv` into Tableau, create a highlight table of average `Temperature_C` by `Room` and hour, a line chart of `Humidity_pct`, and filters for `Room` and `Occupancy`, combine them into a dashboard, and suggest energy-saving actions.
- **Step-by-Step Tableau Instructions**:
  1. **Connect Data**: Open Tableau → **Text File** → select `datasets/Smart_Home_Sensors.csv` (ensure `Timestamp` is parsed as Date & Time).
  2. **Sheet 1 — Average Temperature Highlight Table**:
     - Drag `HOUR(Timestamp)` to **Columns** and `Room` to **Rows**.
     - Drag `Temperature_C` to **Text** and **Color** (change aggregation to **Average (`AVG`)**), and set Marks type to **Square** (Highlight Table).
  3. **Sheet 2 — Humidity Over Time (Line Chart)**:
     - Drag `Timestamp` (exact Date & Time) to **Columns** and `Humidity_pct` to **Rows**.
     - Optionally drag `Room` to **Color** or **Detail**.
  4. **Build Dashboard & Filters**:
     - Create a **New Dashboard** and place both sheets together.
     - Drag `Room` and `Occupancy` (as discrete dimension) to **Filters** → **Show Filter** → apply both to **All Using This Data Source**.
- **Energy-Saving Actions**:
  - **Occupancy-based HVAC scheduling**: Keep cooling off or raise setpoints when rooms are unoccupied (`12:00` midday `Living`/`Kitchen` at `30.1–31.0°C`), and pre-cool just before `08:00`/`18:00` occupancy.
  - **Daylight harvesting**: Unoccupied `12:00` readings show high natural light (`760–820 Lux`); automate blinds/dimmers so artificial lighting stays off when `Light_Lux > 300`.
  - **Demand-controlled ventilation**: Nighttime `Bedroom` (`22:00`) hits `910 ppm` CO₂ with `64%` humidity — trigger fresh-air ventilation only when `CO2_ppm > 800` instead of running exhaust fans continuously.
