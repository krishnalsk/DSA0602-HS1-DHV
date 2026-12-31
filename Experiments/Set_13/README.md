# Set 13 — E-commerce Product Returns

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib seaborn statsmodels plotly kaleido
   ```
2. **Dataset**: [`datasets/Ecommerce_Returns.csv`](datasets/Ecommerce_Returns.csv) (6 e-commerce orders `R01`–`R06`).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Mosaic Plot of Category vs. Returned
- **Aim**: Draw a mosaic plot of `Category` against `Returned` with `statsmodels.graphics.mosaicplot.mosaic()`, and explain how tile area represents proportions.
- **Code**: [`codes/Set13_Exp01_Returns_Mosaic_Plot.py`](codes/Set13_Exp01_Returns_Mosaic_Plot.py)
- **Run Command**: `python codes/Set13_Exp01_Returns_Mosaic_Plot.py`
- **Verified Console Output**:
  ```text
  Returned     No  Yes  All
  Category                 
  Beauty        1    0    1
  Electronics   1    1    2
  Fashion       0    2    2
  Home          1    0    1
  All           3    3    6
  ```
- **Tile Area Interpretation**: Each column width is proportional to the category's share of total orders (`Fashion` and `Electronics` are twice as wide as `Beauty` and `Home`), and each tile's height within a column is proportional to its conditional return probability (`100% Yes` in `Fashion`, `50% Yes` in `Electronics`, `0% Yes` in `Home`/`Beauty`), so **tile area equals joint proportion**.
- **Output**:
  ![Mosaic Plot](outputs/Set13_Exp01_Returns_Mosaic_Plot.png)

---

### Experiment 2: Discount (%) by Return Status (Boxplot + Stripplot)
- **Aim**: Create a boxplot of `Discount_pct` by `Returned` with seaborn, overlay orders with `stripplot()`, and discuss whether heavy discounts are linked with more returns.
- **Code**: [`codes/Set13_Exp02_Discount_Returns_Boxplot.py`](codes/Set13_Exp02_Discount_Returns_Boxplot.py)
- **Run Command**: `python codes/Set13_Exp02_Discount_Returns_Boxplot.py`
- **Verified Console Output**:
  ```text
            mean  median  min  max
  Returned                        
  No        20.0    20.0   10   30
  Yes       35.0    40.0   15   50
  ```
- **Discussion**: Returned orders have a noticeably higher mean (`35.0%`) and median (`40.0%`) discount than non-returned orders (`20.0%` mean/median), driven by heavily discounted `Fashion` items (`40%`, `50%`), suggesting steep markdowns correlate with quality/fit dissatisfaction.
- **Output**:
  ![Discount vs Returned](outputs/Set13_Exp02_Discount_Returns_Boxplot.png)

---

### Experiment 3: Parallel Categories Diagram (`Category -> Returned -> Return_Reason`)
- **Aim**: Build a parallel categories diagram with `plotly.express.parallel_categories()` showing `Category -> Returned -> Return_Reason`, and identify the main return pathway.
- **Code**: [`codes/Set13_Exp03_Parallel_Categories_Returns.py`](codes/Set13_Exp03_Parallel_Categories_Returns.py)
- **Run Command**: `python codes/Set13_Exp03_Parallel_Categories_Returns.py`
- **Main Return Pathway**: **`Fashion -> Returned: Yes -> Size Issue / Quality`** accounts for **2 of the 3 returns (66.7%)**, while `Electronics -> Yes -> Damaged` accounts for the remaining return.
- **Output**:
  ![Parallel Categories](outputs/Set13_Exp03_Parallel_Categories_Returns.png)

---

### Experiment 4: Tableau Return Rate, Return Reason Pie & Dashboard
- **Aim**: Import `Ecommerce_Returns.csv` into Tableau, create a bar chart of return rate (%) by `Category`, a pie chart of `Return_Reason`, a `Category` filter, and a `Discount_pct` slider, and recommend ways to reduce returns.
- **Recommendations**: Add detailed sizing guides/virtual fit tools for `Fashion` (`Size Issue`), tighten QC checks on discounted items (`Quality`), and upgrade protective packaging for `Electronics` (`Damaged`).
