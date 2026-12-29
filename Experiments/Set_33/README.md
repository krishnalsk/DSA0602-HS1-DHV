# Set 33 — Laptop Specifications and Pricing

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib seaborn
   ```
2. **Dataset**: [`datasets/Laptop_Specs_Prices.csv`](datasets/Laptop_Specs_Prices.csv) (6 laptop models `LP1`–`LP6` across `Budget`, `Mid`, and `Premium` segments).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Min–Max Scaled Parallel Coordinates Plot
- **Aim**: Min–max scale `RAM_GB`, `Storage_GB`, `Weight_kg`, `Battery_hrs`, and `Price_Rs`, draw a parallel coordinates plot coloured by `Segment`, and interpret how segments differ.
- **Code**: [`codes/Set33_Exp01_Parallel_Coordinates.py`](codes/Set33_Exp01_Parallel_Coordinates.py)
- **Run Command**:
  ```powershell
  python codes/Set33_Exp01_Parallel_Coordinates.py
  ```
- **Segment Differences**: **Budget** (`LP1`, `LP6`) sits at the bottom of `RAM_GB`, `Storage_GB`, and `Price_Rs`; **Mid** (`LP2`, `LP3`) trades off between balanced portability (`LP2`) and larger storage/dedicated GPU (`LP3`); **Premium** (`LP4`, `LP5`) diverges into two archetypes—heavy high-spec workstation (`LP4`: max RAM/storage/weight/price, lowest battery) vs ultraportable (`LP5`: lightest weight, longest 15-hr battery).
- **Output**:
  ![Parallel Coordinates Plot](outputs/Set33_Exp01_Parallel_Coordinates.png)

---

### Experiment 2: Weight vs. Battery Life (Median Reference Lines & Quadrants)
- **Aim**: Plot `Weight_kg` against `Battery_hrs`, draw reference lines at the median of each variable, and identify the models in the "light and long-lasting" quadrant.
- **Code**: [`codes/Set33_Exp02_Weight_Battery_Quadrants.py`](codes/Set33_Exp02_Weight_Battery_Quadrants.py)
- **Run Command**:
  ```powershell
  python codes/Set33_Exp02_Weight_Battery_Quadrants.py
  ```
- **Verified Console Output**:
  ```text
  Median Weight_kg: 1.75 kg | Median Battery_hrs: 6.50 hrs

  Light and Long-Lasting Quadrant Models:
  Model_ID Segment  Weight_kg  Battery_hrs
       LP1  Budget        1.7            7
       LP2     Mid        1.6            9
       LP5 Premium        1.3           15
  ```
- **Quadrant Interpretation**: Using the medians (`Weight <= 1.75 kg` and `Battery >= 6.50 hrs`), the top-left **"light and long-lasting"** quadrant contains **`LP5` (Premium, 1.3 kg, 15 hrs)**, **`LP2` (Mid, 1.6 kg, 9 hrs)**, and **`LP1` (Budget, 1.7 kg, 7 hrs)** — while `LP3`, `LP4`, and `LP6` sit in the heavier, shorter-battery bottom-right quadrant.
- **Output**:
  ![Weight vs Battery Quadrants](outputs/Set33_Exp02_Weight_Battery_Quadrants.png)

---

### Experiment 3: Sorted Price Bar Chart (`'viridis'` Palette)
- **Aim**: Draw a sorted bar chart of `Price_Rs` with value labels (`ax.bar_label()`), coloured by `Processor` with `'viridis'`, and explain why `'viridis'` is colour-blind safe.
- **Code**: [`codes/Set33_Exp03_Sorted_Price_Viridis.py`](codes/Set33_Exp03_Sorted_Price_Viridis.py)
- **Run Command**:
  ```powershell
  python codes/Set33_Exp03_Sorted_Price_Viridis.py
  ```
- **Colour-Blind Safety**: `'viridis'` varies monotonically in **luminance (perceived brightness)** from dark purple (`i7`) through teal (`i5`, `Ryzen 5`) to bright yellow-green (`Ryzen 3`), so every bar remains distinguishable for readers with deuteranopia, protanopia, tritanopia, and in greyscale print.
- **Output**:
  ![Sorted Price Viridis](outputs/Set33_Exp03_Sorted_Price_Viridis.png)

---

### Experiment 4: Tableau Price vs. RAM, Segment Averages & Budget Recommender Dashboard
- **Aim**: Import `Laptop_Specs_Prices.csv` into Tableau, create a scatter plot of `Price_Rs` vs `RAM_GB`, a bar chart of average price by `Segment`, a `GPU` filter, and a maximum-budget parameter to recommend laptops within budget.
- **Step-by-Step Tableau Instructions**:
  1. Connect `datasets/Laptop_Specs_Prices.csv`.
  2. Create Parameter `Max Budget (Rs)` (Integer, e.g., `30000`–`150000`) and Calculated Field `Within Budget`: `[Price_Rs] <= [Max Budget (Rs)]`.
  3. **Sheet 1**: Scatter of `RAM_GB` vs `Price_Rs`, `Model_ID` on Label, `Within Budget` on Color/Filter (`True`).
  4. **Sheet 2**: Bar chart of `Segment` vs `AVG(Price_Rs)`.
  5. Combine into a **Dashboard** with `GPU` filter and `Max Budget (Rs)` slider.
