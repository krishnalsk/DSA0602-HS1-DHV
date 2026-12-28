# Set 11 — Movie Box Office and OTT Performance

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas numpy matplotlib plotly kaleido
   ```
2. **Dataset**: [`datasets/Movie_Performance.csv`](datasets/Movie_Performance.csv) (6 movies `M01`–`M06` across Tamil, Hindi, Telugu, Malayalam, and Kannada).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Diverging ROI Horizontal Bar Chart
- **Aim**: Calculate return on investment (`(Box_Office_Cr - Budget_Cr) / Budget_Cr`) and draw a diverging horizontal bar chart of ROI relative to the average ROI, with above-average and below-average bars in different colours.
- **Code**: [`codes/Set11_Exp01_Diverging_ROI_Bars.py`](codes/Set11_Exp01_Diverging_ROI_Bars.py)
- **Run Command**:
  ```powershell
  python codes/Set11_Exp01_Diverging_ROI_Bars.py
  ```
- **Verified Console Output**:
  ```text
  Movie_ID  Language   ROI  ROI_vs_Avg
       M05     Hindi 0.409      -1.221
       M03    Telugu 0.778      -0.852
       M02     Hindi 1.375      -0.255
       M06   Kannada 1.750       0.120
       M01     Tamil 1.800       0.170
       M04 Malayalam 3.667       2.037

  Average ROI: 1.630 (163.0%)
  ```
- **Output**:
  ![ROI Relative to Average ROI](outputs/Set11_Exp01_Diverging_ROI_Bars.png)

---

### Experiment 2: Budget vs Box Office on Log–Log Axes (Break-Even Line)
- **Aim**: Plot `Budget_Cr` against `Box_Office_Cr` on log–log axes and add a `y = x` break-even reference line, explaining what it means to fall above or below the line.
- **Code**: [`codes/Set11_Exp02_LogLog_Breakeven.py`](codes/Set11_Exp02_LogLog_Breakeven.py)
- **Run Command**:
  ```powershell
  python codes/Set11_Exp02_LogLog_Breakeven.py
  ```
- **Verified Console Output**:
  ```text
  Above Break-Even    6
  Name: count, dtype: int64
  ```
- **Interpretation**:
  - **Above the `y = x` line**: `Box_Office_Cr > Budget_Cr`, meaning the movie recovered its production budget and generated a **profit** (all 6 movies in this dataset lie above the line, with `M04` and `M01` furthest above in relative/absolute terms).
  - **Below the `y = x` line**: `Box_Office_Cr < Budget_Cr`, meaning the movie **lost money** at the box office.
- **Output**:
  ![Budget vs Box Office Log-Log](outputs/Set11_Exp02_LogLog_Breakeven.png)

---

### Experiment 3: Box Office Treemap by Language and Genre
- **Aim**: Create a treemap of `Box_Office_Cr` grouped by `Language` and `Genre` with `plotly.express.treemap()`, and identify the language that dominates collections.
- **Code**: [`codes/Set11_Exp03_BoxOffice_Treemap.py`](codes/Set11_Exp03_BoxOffice_Treemap.py)
- **Run Command**:
  ```powershell
  python codes/Set11_Exp03_BoxOffice_Treemap.py
  ```
- **Verified Console Output**:
  ```text
  Total Box Office by Language (Cr):
  Language
  Tamil        420
  Hindi        405
  Telugu       160
  Malayalam     70
  Kannada       55
  Name: Box_Office_Cr, dtype: int64
  ```
- **Dominant Language**:
  - **Tamil** leads total box-office collections at **420 Cr (38%)** from a single Action release (`M01`), narrowly ahead of **Hindi** (**405 Cr / 37%** across Action `310 Cr` and Drama `95 Cr`).
- **Output**:
  ![Box Office Collections Treemap](outputs/Set11_Exp03_BoxOffice_Treemap.png)

---

### Experiment 4: Tableau OTT Collections, IMDb Rating vs ROI & Dashboard
- **Aim**: Import `Movie_Performance.csv` into Tableau, create a bar chart of total `Box_Office_Cr` by `OTT_Platform` and a scatter plot of `IMDb_Rating` against `ROI` (calculated field), add filters for `Language` and `Genre`, build a dashboard, and discuss whether high ratings mean high earnings.
- **Step-by-Step Tableau Instructions**:
  1. **Connect Data**: Open Tableau → **Text File** → select `datasets/Movie_Performance.csv`.
  2. **Create Calculated Field `ROI`**:
     - **Analysis > Create Calculated Field...** → Name: `ROI` → Formula: `([Box_Office_Cr] - [Budget_Cr]) / [Budget_Cr]`.
  3. **Sheet 1 — Total Box Office by OTT Platform (Bar Chart)**:
     - Drag `OTT_Platform` to **Columns** and `Box_Office_Cr` (`SUM`) to **Rows** (sort descending: Prime `490 Cr`, Netflix `405 Cr`, Hotstar `160 Cr`, Zee5 `55 Cr`).
  4. **Sheet 2 — IMDb Rating vs ROI (Scatter Plot)**:
     - Drag `IMDb_Rating` to **Columns** and `ROI` to **Rows**.
     - Drag `Movie_ID` to **Detail** and **Label**, and `Language` / `Genre` to **Color** or **Tooltip**.
  5. **Build Dashboard & Filters**:
     - Create a **New Dashboard**, place both sheets side by side, and add `Language` and `Genre` filters (**Show Filter** → **Apply to All Using This Data Source**).
- **Do High Ratings Mean High Earnings?**:
  - **High ratings strongly align with high ROI, not necessarily highest raw box-office gross**: `M04` (`IMDb 8.4`) achieves the highest ROI (**3.67 / 367%**) on a small `15 Cr` budget (`70 Cr` gross), and `M02` (`IMDb 8.1`) earns `1.38` ROI (`95 Cr`). Meanwhile, `M05` (`IMDb 6.5`, lowest rating) has the **second-highest gross (`310 Cr`)** due to its massive `220 Cr` budget, yet delivers the **lowest ROI (`0.41`)**.
