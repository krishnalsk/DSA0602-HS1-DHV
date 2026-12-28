# Set 07 — Wearable Fitness Tracker Analysis

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib seaborn scipy
   ```
2. **Dataset**: [`datasets/Fitness_Tracker_Data.csv`](datasets/Fitness_Tracker_Data.csv) (6 users `W01`–`W06` with age, steps, active minutes, calories burned, sleep hours, and resting heart rate).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Clustered Correlogram
- **Aim**: Compute the correlation matrix of all numeric variables and draw a clustered correlogram with `seaborn.clustermap()` using the diverging `'coolwarm'` colormap, and identify the strongest positive and negative relationships.
- **Code**: [`codes/Set07_Exp01_Clustered_Correlogram.py`](codes/Set07_Exp01_Clustered_Correlogram.py)
- **Run Command**:
  ```powershell
  python codes/Set07_Exp01_Clustered_Correlogram.py
  ```
- **Verified Console Output**:
  ```text
  Correlation Matrix:
                      Age  Daily_Steps  ...  Sleep_Hours  Resting_HR
  Age              1.000        0.333  ...        0.299      -0.307
  Daily_Steps      0.333        1.000  ...        0.995      -0.991
  Active_Minutes   0.394        0.996  ...        0.994      -0.990
  Calories_Burned  0.272        0.204  ...        0.139      -0.161
  Sleep_Hours      0.299        0.995  ...        1.000      -0.996
  Resting_HR      -0.307       -0.991  ...       -0.996       1.000

  [6 rows x 6 columns]
  ```
- **Relationship Interpretation**:
  - **Strongest Positive Relationships**: `Daily_Steps` & `Active_Minutes` (`r = 1.00` / `0.996`), `Daily_Steps` & `Sleep_Hours` (`r = 0.995`), and `Active_Minutes` & `Sleep_Hours` (`r = 0.994`) — more active users consistently get more sleep.
  - **Strongest Negative Relationships**: `Sleep_Hours` & `Resting_HR` (`r = -0.996`), `Daily_Steps` & `Resting_HR` (`r = -0.991`), and `Active_Minutes` & `Resting_HR` (`r = -0.990`) — higher fitness activity and better sleep strongly correspond to a lower resting heart rate.
- **Output**:
  ![Clustered Correlogram](outputs/Set07_Exp01_Clustered_Correlogram.png)

---

### Experiment 2: Daily Steps vs Sleep Hours with Density Contours
- **Aim**: Create a scatter plot of `Daily_Steps` against `Sleep_Hours` with `alpha=0.6`, overlay density contour lines with `seaborn.kdeplot()`, and interpret the pattern.
- **Code**: [`codes/Set07_Exp02_Steps_Sleep_KDE.py`](codes/Set07_Exp02_Steps_Sleep_KDE.py)
- **Run Command**:
  ```powershell
  python codes/Set07_Exp02_Steps_Sleep_KDE.py
  ```
- **Verified Console Output**:
  ```text
  Correlation (Daily_Steps vs Sleep_Hours): 0.9945
  ```
- **Pattern Interpretation**:
  - The scatter points and elongated diagonal KDE contour ellipses show a **tight, positive linear relationship** (`r = 0.9945`): as `Daily_Steps` increases from `4,300` (`W04`) to `11,200` (`W03`), `Sleep_Hours` rises steadily from `5.5` to `7.8` hours.
  - The densest central cluster sits around `6,200–9,500` steps and `6.1–7.2` hours of sleep (`W02`, `W06`, `W05`, `W01`).
- **Output**:
  ![Daily Steps vs Sleep Hours with KDE](outputs/Set07_Exp02_Steps_Sleep_KDE.png)

---

### Experiment 3: Standardised User Profile Heatmap (Z-Scores)
- **Aim**: Standardise the numeric variables with `scipy.stats.zscore()` and draw a heatmap (`User x Variable`) with the `'RdBu_r'` colormap centred at zero (`center=0`), and describe the profile of each user.
- **Code**: [`codes/Set07_Exp03_ZScore_User_Heatmap.py`](codes/Set07_Exp03_ZScore_User_Heatmap.py)
- **Run Command**:
  ```powershell
  python codes/Set07_Exp03_ZScore_User_Heatmap.py
  ```
- **Verified Console Output**:
  ```text
  Standardised Z-Scores:
             Age  Daily_Steps  ...  Sleep_Hours  Resting_HR
  User_ID                     ...                         
  W01     -1.23         0.77  ...         0.73       -0.74
  W02     -0.52        -0.71  ...        -0.73        0.63
  W03      0.89         1.54  ...         1.53       -1.43
  W04     -0.92        -1.57  ...        -1.53        1.66
  W05      0.18         0.14  ...         0.33       -0.40
  W06      1.60        -0.17  ...        -0.33        0.29

  [6 rows x 6 columns]
  ```
- **User Profiles**:
  - **W01 (24, Female)**: Youngest user (`z = -1.23`); above-average steps (`+0.77`), active minutes (`+0.63`), and sleep (`+0.73`), with a healthy low resting HR (`-0.74`).
  - **W02 (31, Male)**: Below-average steps (`-0.71`), active minutes (`-0.78`), and sleep (`-0.73`), higher resting HR (`+0.63`), yet highest calories burned (`+1.49`).
  - **W03 (45, Female)**: Most active & fittest profile — highest steps (`+1.54`), active minutes (`+1.57`), and sleep (`+1.53`), with the lowest resting HR (`-1.43`).
  - **W04 (27, Male)**: Most sedentary profile — lowest steps (`-1.57`), active minutes (`-1.57`), and sleep (`-1.53`), and highest resting HR (`+1.66`).
  - **W05 (38, Female)**: Balanced/near-average across steps (`+0.14`), active minutes (`+0.26`), and sleep (`+0.33`), with the lowest calories burned (`-1.37`).
  - **W06 (52, Male)**: Oldest user (`+1.60`); near-average activity (`-0.17` steps, `-0.10` active minutes) and slightly higher calories (`+0.42`).
- **Output**:
  ![Standardised Fitness Profile Heatmap](outputs/Set07_Exp03_ZScore_User_Heatmap.png)

---

### Experiment 4: Tableau Bar Chart, Scatter + Trend Line & Dashboard
- **Aim**: Import `Fitness_Tracker_Data.csv` into Tableau, create a bar chart of average `Daily_Steps` by `Gender`, a scatter plot of `Active_Minutes` against `Calories_Burned` with a trend line, add `Age` bins as a filter, and combine them into a dashboard.
- **Step-by-Step Tableau Instructions**:
  1. **Connect Data**: Open Tableau → **Text File** → select `datasets/Fitness_Tracker_Data.csv`.
  2. **Create Age Bins**: Right-click `Age` in the Data pane → **Create > Bins...** (e.g., Size of bins = `10`) to create `Age (bin)`.
  3. **Sheet 1 — Average Daily Steps by Gender**:
     - Drag `Gender` to **Columns** and `Daily_Steps` to **Rows**.
     - Change `Daily_Steps` aggregation from `SUM` to **Average (`AVG`)**.
     - Drag `Age (bin)` to **Filters** → **Show Filter**.
  4. **Sheet 2 — Active Minutes vs Calories Burned**:
     - Drag `Active_Minutes` to **Columns** and `Calories_Burned` to **Rows** (turn off **Analysis > Aggregate Measures** or place `User_ID` on **Detail** so all 6 users plot as individual points).
     - Switch to the **Analytics** pane → drag **Trend Line** (**Linear**) onto the view.
     - Drag `Age (bin)` to **Filters** → apply to **All Using This Data Source**.
  5. **Build Dashboard**:
     - Create a **New Dashboard**, place both sheets side by side, and keep the `Age (bin)` filter visible to interactively filter both views.
- **Activity Level Interpretation**:
  - **Gender comparison**: Female users average **9,600** daily steps (`W01`, `W03`, `W05`) compared to **5,967** for Male users (`W02`, `W04`, `W06`), showing substantially higher step activity among females in this sample.
  - **Active Minutes vs Calories**: The linear trend line slopes only weakly upward (`r = 0.17`), because `W02` burns the highest calories (`2,400`) despite only `35` active minutes, indicating that factors beyond active minutes (such as body mass/basal metabolic rate or exercise intensity) also drive total calories burned.
