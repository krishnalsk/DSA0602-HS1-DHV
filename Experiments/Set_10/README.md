# Set 10 — T20 Cricket Batting Performance

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas numpy matplotlib pywaffle
   ```
2. **Dataset**: [`datasets/T20_Batting_Stats.csv`](datasets/T20_Batting_Stats.csv) (6 T20 batters `P01`–`P06` across Teams A–F and Roles `Opener`, `Middle`, `Finisher`).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Fours & Sixes Grouped Bar Chart
- **Aim**: Draw a grouped bar chart of `Fours` and `Sixes` for every player using `numpy` offsets for bar positions in Matplotlib, and identify the most boundary-dependent batter.
- **Code**: [`codes/Set10_Exp01_Fours_Sixes_Grouped_Bars.py`](codes/Set10_Exp01_Fours_Sixes_Grouped_Bars.py)
- **Run Command**:
  ```powershell
  python codes/Set10_Exp01_Fours_Sixes_Grouped_Bars.py
  ```
- **Verified Console Output**:
  ```text
  Player_ID  Fours  Sixes  Boundary_Runs  Boundary_Share_pct
        P01     48     22            324               62.31
        P02     30     25            270               65.85
        P03     55     30            400               65.57
        P04     15     21            186               71.54
        P05     28     14            196               51.58
        P06     12     16            144               68.57
  ```
- **Most Boundary-Dependent Batter**:
  - **By percentage of runs from boundaries**: **`P04`** (`Team_D`, Finisher) is the most boundary-dependent batter, scoring **71.54%** (`186 / 260`) of their runs in boundaries (`15` fours + `21` sixes), followed by **`P06`** (`68.57%`).
  - **By total boundary count & volume**: **`P03`** (`Team_C`, Opener) hits the most boundaries overall (`55` fours + `30` sixes = `400` boundary runs, `65.57%`).
- **Output**:
  ![Fours and Sixes by Player](outputs/Set10_Exp01_Fours_Sixes_Grouped_Bars.png)

---

### Experiment 2: P03 Boundary Share — 10×10 Waffle Chart
- **Aim**: Calculate the share of runs scored in boundaries (`(4 * Fours + 6 * Sixes) / Runs`) for player `P03` and display it as a `10 x 10` waffle chart with the `pywaffle` package.
- **Code**: [`codes/Set10_Exp02_P03_Boundary_Waffle.py`](codes/Set10_Exp02_P03_Boundary_Waffle.py)
- **Run Command**:
  ```powershell
  python codes/Set10_Exp02_P03_Boundary_Waffle.py
  ```
- **Verified Console Output**:
  ```text
  P03 Boundary Runs: 400/610 (65.57%)
  ```
- **Output**:
  ![P03 Boundary vs Non-Boundary Run Share](outputs/Set10_Exp02_P03_Boundary_Waffle.png)

---

### Experiment 3: Balls Faced vs Runs (Bubble Size = Sixes, Highlight SR > 145)
- **Aim**: Plot `Balls_Faced` against `Runs` with marker size showing `Sixes`, label every point with `ax.annotate()`, and highlight players with `Strike_Rate > 145` in a contrasting colour.
- **Code**: [`codes/Set10_Exp03_Balls_Runs_Bubble_Highlight.py`](codes/Set10_Exp03_Balls_Runs_Bubble_Highlight.py)
- **Run Command**:
  ```powershell
  python codes/Set10_Exp03_Balls_Runs_Bubble_Highlight.py
  ```
- **Verified Console Output**:
  ```text
  Player_ID  Balls_Faced  Runs  Sixes  Strike_Rate
        P01          380   520     22        136.8
        P02          290   410     25        141.4
        P03          420   610     30        145.2
        P04          160   260     21        162.5
        P05          300   380     14        126.7
        P06          140   210     16        150.0
  ```
- **Output**:
  ![Balls Faced vs Runs Bubble Chart](outputs/Set10_Exp03_Balls_Runs_Bubble_Highlight.png)

---

### Experiment 4: Tableau Runs by Team, Strike Rate vs Runs & Dashboard
- **Aim**: Import `T20_Batting_Stats.csv` into Tableau, create a bar chart of total `Runs` by `Team`, a scatter plot of `Strike_Rate` against `Runs`, add a `Role` filter with tooltips showing all statistics, build a dashboard, and pick the most valuable player.
- **Step-by-Step Tableau Instructions**:
  1. **Connect Data**: Open Tableau → **Text File** → select `datasets/T20_Batting_Stats.csv`.
  2. **Sheet 1 — Total Runs by Team (Bar Chart)**:
     - Drag `Team` to **Columns** and `Runs` (`SUM`) to **Rows** (sort descending).
     - Drag `Player_ID`, `Role`, `Matches`, `Balls_Faced`, `Fours`, `Sixes`, and `Strike_Rate` to **Tooltip** so all stats appear on hover.
  3. **Sheet 2 — Strike Rate vs Runs (Scatter Plot)**:
     - Drag `Runs` to **Columns** and `Strike_Rate` to **Rows**.
     - Drag `Player_ID` to **Detail** and **Label**, `Role` to **Color**, and all remaining stats (`Team`, `Matches`, `Balls_Faced`, `Fours`, `Sixes`) to **Tooltip**.
  4. **Build Dashboard & Role Filter**:
     - Create a **New Dashboard**, place both sheets side by side, and drag `Role` to **Filters** → **Show Filter** → apply to **All Using This Data Source**.
- **Most Valuable Player (MVP) Selection**:
  - **`P03` (`Team_C`, Opener)** is the overall MVP: leads the tournament in total **Runs (`610`)**, **Fours (`55`)**, and **Sixes (`30`)** across `14` matches while still maintaining a high **Strike Rate (`145.2`)**, combining both top-order volume and aggressive scoring.
  - *(Note: **`P04`** has the highest Strike Rate at `162.5` in a Finisher role, making them the most explosive impact finisher, but `P03` delivers more than double the total runs.)*
