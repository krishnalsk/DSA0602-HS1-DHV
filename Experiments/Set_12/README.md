# Set 12 — Music Streaming Audio Features

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas numpy matplotlib seaborn scikit-learn
   ```
2. **Dataset**: [`datasets/Music_Streaming_Tracks.csv`](datasets/Music_Streaming_Tracks.csv) (6 tracks `S01`–`S06` across `Pop`, `Hip-Hop`, `Rock`, `Classical`, `EDM`, and `Indie`).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: PCA Biplot (StandardScaler + scikit-learn)
- **Aim**: Scale `Tempo_BPM`, `Energy`, `Danceability`, `Valence`, and `Duration_sec` with `StandardScaler`, perform PCA with `scikit-learn`, draw a PCA biplot (scores + loading arrows), and explain which features drive the first two components.
- **Code**: [`codes/Set12_Exp01_PCA_Biplot.py`](codes/Set12_Exp01_PCA_Biplot.py)
- **Run Command**:
  ```powershell
  python codes/Set12_Exp01_PCA_Biplot.py
  ```
- **Verified Console Output**:
  ```text
  Explained Variance Ratio: [0.6898 0.2041]

  PCA Loadings:
                   PC1    PC2
  Tempo_BPM    -0.396  0.600
  Energy       -0.460  0.491
  Danceability -0.492 -0.305
  Valence      -0.375 -0.486
  Duration_sec  0.499  0.263
  ```
- **Component Drivers**:
  - **PC1 (69.0% variance)**: Separates long, low-energy classical music (`S04`, positive `Duration_sec = +0.499`) from high-energy, danceable, upbeat modern tracks (`Danceability = -0.492`, `Energy = -0.460`, `Tempo_BPM = -0.396`, `Valence = -0.375`).
  - **PC2 (20.4% variance)**: Contrasts fast, high-energy tracks (`Tempo_BPM = +0.600`, `Energy = +0.491`, e.g., `Rock S03` and `EDM S05`) against mood/groove-driven tracks (`Valence = -0.486`, `Danceability = -0.305`, e.g., `Indie S06`, `Hip-Hop S02`, `Pop S01`).
- **Output**:
  ![PCA Biplot](outputs/Set12_Exp01_PCA_Biplot.png)

---

### Experiment 2: Radar Chart of Pop, Rock & Classical Profiles
- **Aim**: Draw a radar chart on Matplotlib polar axes comparing the `Energy`, `Danceability`, and `Valence` profiles of `Pop`, `Rock`, and `Classical` tracks.
- **Code**: [`codes/Set12_Exp02_Radar_Chart_Profiles.py`](codes/Set12_Exp02_Radar_Chart_Profiles.py)
- **Run Command**:
  ```powershell
  python codes/Set12_Exp02_Radar_Chart_Profiles.py
  ```
- **Verified Console Output**:
  ```text
             Energy  Danceability  Valence
  Genre                                   
  Pop          0.72          0.80     0.65
  Rock         0.88          0.52     0.40
  Classical    0.20          0.25     0.30
  ```
- **Output**:
  ![Radar Chart Profiles](outputs/Set12_Exp02_Radar_Chart_Profiles.png)

---

### Experiment 3: Horizontal Lollipop Chart of Streams (Set2 Palette)
- **Aim**: Create a horizontal lollipop chart of `Streams_Mn` sorted in descending order, coloured by `Genre` with the seaborn `'Set2'` palette, and state which audio features the top tracks share.
- **Code**: [`codes/Set12_Exp03_Streams_Lollipop.py`](codes/Set12_Exp03_Streams_Lollipop.py)
- **Run Command**:
  ```powershell
  python codes/Set12_Exp03_Streams_Lollipop.py
  ```
- **Verified Console Output**:
  ```text
  Track_ID     Genre  Energy  Danceability  Streams_Mn
       S02   Hip-Hop    0.68          0.85         410
       S01       Pop    0.72          0.80         320
       S05       EDM    0.92          0.75         280
       S03      Rock    0.88          0.52         150
       S06     Indie    0.45          0.60          90
       S04 Classical    0.20          0.25          25
  ```
- **Shared Audio Features of Top Tracks**:
  - The top 3 streamed tracks (`Hip-Hop 410 Mn`, `Pop 320 Mn`, `EDM 280 Mn`) all share **high Danceability (`0.75–0.85`)** and **high Energy (`0.68–0.92`)**, with relatively compact durations (`180–210 sec`).
- **Output**:
  ![Streams Lollipop Chart](outputs/Set12_Exp03_Streams_Lollipop.png)

---

### Experiment 4: Tableau Energy vs Danceability, Streams by Genre & Dashboard
- **Aim**: Import `Music_Streaming_Tracks.csv` into Tableau, create a scatter plot of `Energy` against `Danceability` with size showing `Streams_Mn` and colour showing `Genre`, and a bar chart of streams by `Genre`, add a `Genre` filter, and build a dashboard.
- **Step-by-Step Tableau Instructions**:
  1. **Connect Data**: Open Tableau → **Text File** → select `datasets/Music_Streaming_Tracks.csv`.
  2. **Sheet 1 — Energy vs Danceability (Bubble Scatter)**:
     - Drag `Energy` to **Columns** and `Danceability` to **Rows**.
     - Drag `Streams_Mn` to **Size**, `Genre` to **Color**, and `Track_ID` to **Detail** / **Label**.
  3. **Sheet 2 — Streams by Genre (Bar Chart)**:
     - Drag `Genre` to **Columns** (or **Rows**) and `Streams_Mn` (`SUM`) to **Rows** (or **Columns**), sorted descending (`Hip-Hop 410`, `Pop 320`, `EDM 280`, `Rock 150`, `Indie 90`, `Classical 25`).
  4. **Build Dashboard & Filter**:
     - Create a **New Dashboard**, place both sheets side by side, and drag `Genre` to **Filters** → **Show Filter** → apply to **All Using This Data Source**.
