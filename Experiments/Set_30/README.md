# Set 30 — Global Earthquake Events

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib cartopy
   ```
2. **Dataset**: [`datasets/Earthquake_Events.csv`](datasets/Earthquake_Events.csv) (6 global earthquake events `EQ1`–`EQ6`).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: World Map — Robinson vs. PlateCarree (Cartopy)
- **Aim**: Plot the events on a world map in the Robinson projection (`ccrs.Robinson()`) with marker size showing `Magnitude` and colour showing `Depth_km`, and compare with `PlateCarree`.
- **Code**: [`codes/Set30_Exp01_Cartopy_Robinson_vs_PlateCarree.py`](codes/Set30_Exp01_Cartopy_Robinson_vs_PlateCarree.py)
- **Run Command**:
  ```powershell
  python codes/Set30_Exp01_Cartopy_Robinson_vs_PlateCarree.py
  ```
- **Projection Comparison**: `Robinson` is a pseudo-cylindrical compromise projection that curves meridians to reduce polar area distortion and look visually balanced, whereas `PlateCarree` maps longitude/latitude as a flat rectangular grid (stretching high-latitude regions horizontally).
- **Output**:
  ![Robinson vs PlateCarree](outputs/Set30_Exp01_Cartopy_Robinson_vs_PlateCarree.png)

---

### Experiment 2: Magnitude vs. Inverted Depth Axis
- **Aim**: Plot `Magnitude` against `Depth_km` with the depth axis inverted (`ax.invert_yaxis()`) so that deeper events appear lower, and interpret the pattern.
- **Code**: [`codes/Set30_Exp02_Magnitude_vs_Inverted_Depth.py`](codes/Set30_Exp02_Magnitude_vs_Inverted_Depth.py)
- **Run Command**:
  ```powershell
  python codes/Set30_Exp02_Magnitude_vs_Inverted_Depth.py
  ```
- **Verified Console Output**:
  ```text
  Event_ID    Region  Depth_km  Magnitude
       EQ1  Himalaya        10        5.4
       EQ6    Turkey        15        5.6
       EQ5     Chile        25        7.2
       EQ2   Andaman        35        6.1
       EQ3     Japan        60        6.8
       EQ4 Indonesia       120        5.9
  ```
- **Pattern Interpretation**: Inverting the y-axis places Earth's surface (`0 km`) at the top and deeper hypocenters downward (`120 km` at bottom). Shallow-to-intermediate subduction events like `EQ5` (`Chile`, `25 km`, `M7.2`) and `EQ3` (`Japan`, `60 km`, `M6.8`) produce the largest magnitudes and highest felt reports (`5,100` and `2,400`), whereas the deepest event `EQ4` (`Indonesia`, `120 km`) has moderate magnitude (`M5.9`) and fewer surface felt reports (`300`).
- **Output**:
  ![Magnitude vs Inverted Depth](outputs/Set30_Exp02_Magnitude_vs_Inverted_Depth.png)

---

### Experiment 3: Seismic Energy Released (Log Scale)
- **Aim**: Calculate the energy released (`10^(1.5 * Magnitude + 4.8)` joules) and plot it on a log scale, explaining why a 1-point rise in magnitude is a large increase in energy.
- **Code**: [`codes/Set30_Exp03_Earthquake_Energy_LogScale.py`](codes/Set30_Exp03_Earthquake_Energy_LogScale.py)
- **Run Command**:
  ```powershell
  python codes/Set30_Exp03_Earthquake_Energy_LogScale.py
  ```
- **Verified Console Output**:
  ```text
  Event_ID    Region  Magnitude     Energy_J
       EQ1  Himalaya        5.4 7.943282e+12
       EQ6    Turkey        5.6 1.584893e+13
       EQ4 Indonesia        5.9 4.466836e+13
       EQ2   Andaman        6.1 8.912509e+13
       EQ3     Japan        6.8 1.000000e+15
       EQ5     Chile        7.2 3.981072e+15
  ```
- **Why +1 Magnitude = Large Energy Jump**: Because magnitude sits in the base-10 exponent (`1.5 * M`), a `+1.0` increase in magnitude multiplies released energy by $10^{1.5} \approx 31.6\times$ (and `+2.0` multiplies it by $10^3 = 1,000\times$).
- **Output**:
  ![Earthquake Energy Log Scale](outputs/Set30_Exp03_Earthquake_Energy_LogScale.png)

---

### Experiment 4: Tableau Earthquake Map, Pages Animation & Dashboard
- **Aim**: Import `Earthquake_Events.csv` into Tableau, create a map with size showing `Magnitude`, use **Pages** to animate by `Event_Date`, add a `Region` filter, build a dashboard, and describe the global distribution.
- **Step-by-Step Tableau Instructions**:
  1. Connect `datasets/Earthquake_Events.csv` (ensure `Latitude` and `Longitude` have Geographic Roles).
  2. Double-click `Latitude` and `Longitude` to generate the map; drag `Event_ID` to **Detail**, `Magnitude` to **Size**, and `Depth_km` to **Color**.
  3. Drag `Event_Date` (exact date) to the **Pages** shelf to animate events chronologically.
  4. Drag `Region` to **Filters** → **Show Filter**, and place the map + controls onto a **New Dashboard**.
- **Global Distribution**: Events cluster along major tectonic plate boundaries — the **Pacific Ring of Fire** (`Japan`, `Indonesia`, `Chile`), the **Andaman–Sumatra** subduction zone, and the **Alpine–Himalayan** belt (`Himalaya`, `Turkey`).
