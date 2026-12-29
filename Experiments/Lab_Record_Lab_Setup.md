# DSA0602 — Professional Lab Record
## Lab Setup: Python Environment, BI Tools & Set 1 Dataset (`EV_Charging_Sessions.csv`)

---

### 1. Aim
To set up the data handling and visualization environment by installing Python (Anaconda / Jupyter) with `pandas`, `matplotlib`, and `seaborn`, configuring Tableau Public and Power BI Desktop, and creating & verifying the Set 1 dataset [`EV_Charging_Sessions.csv`](Set_01/datasets/EV_Charging_Sessions.csv).

---

### 2. Software & Tools Setup Procedure

#### A. Python (Anaconda / Jupyter) & Visualization Libraries
1. Install **Anaconda Distribution** (or Python 3.11+) and launch **Jupyter Notebook / Python IDLE**.
2. Install/verify the core libraries in PowerShell or Anaconda Prompt:
   ```powershell
   python -m pip install pandas matplotlib seaborn notebook
   ```
   *(Additional libraries used across later sets: `numpy`, `statsmodels`, `scipy`, `scikit-learn`, `plotly`, `kaleido`, `pywaffle`, `cartopy`.)*

#### B. Tableau Public & Power BI Desktop
1. **Tableau Public**: Download and install Tableau Public Desktop from `public.tableau.com`; connect CSV datasets via **Connect > To a File > Text File**.
2. **Power BI Desktop**: Install Power BI Desktop from Microsoft Store or `powerbi.microsoft.com`; import CSV datasets via **Home > Get Data > Text/CSV**.

#### C. Create Set 1 Dataset (`EV_Charging_Sessions.csv`)
File: [`Set_01/datasets/EV_Charging_Sessions.csv`](Set_01/datasets/EV_Charging_Sessions.csv)

| Session_ID | Station_City | Charger_Type | Start_Hour | Energy_kWh | Duration_min | Cost_Rs | Session_Date |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| E01 | Chennai | Fast | 8 | 32.5 | 45 | 520 | 2025-01-06 |
| E02 | Bengaluru | Slow | 14 | 18.2 | 120 | 260 | 2025-01-06 |
| E03 | Chennai | Fast | 19 | 40.1 | 55 | 640 | 2025-02-10 |
| E04 | Hyderabad | Slow | 22 | 15.6 | 150 | 230 | 2025-02-10 |
| E05 | Bengaluru | Fast | 18 | 36.8 | 50 | 590 | 2025-03-14 |
| E06 | Hyderabad | Fast | 7 | 28.4 | 40 | 455 | 2025-03-14 |

---

### 3. Verification Script
```python
import sys
import pandas as pd
import matplotlib
import seaborn as sns

print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)
print("matplotlib:", matplotlib.__version__)
print("seaborn:", sns.__version__)

df = pd.read_csv("Set_01/datasets/EV_Charging_Sessions.csv")
print("\nDataset Shape:", df.shape)
print(df.to_string(index=False))
```

---

### 4. Execution & Verified Output
**Command**:
```powershell
python -c "import sys, pandas, matplotlib, seaborn; print('Python:', sys.version.split()[0]); print('pandas:', pandas.__version__); print('matplotlib:', matplotlib.__version__); print('seaborn:', seaborn.__version__)"
Get-Content Experiments/Set_01/datasets/EV_Charging_Sessions.csv
```

**Observed Output**:
```text
Python: 3.11.9
pandas: 2.2.3
matplotlib: 3.10.3
seaborn: 0.13.2

Session_ID,Station_City,Charger_Type,Start_Hour,Energy_kWh,Duration_min,Cost_Rs,Session_Date
E01,Chennai,Fast,8,32.5,45,520,2025-01-06
E02,Bengaluru,Slow,14,18.2,120,260,2025-01-06
E03,Chennai,Fast,19,40.1,55,640,2025-02-10
E04,Hyderabad,Slow,22,15.6,150,230,2025-02-10
E05,Bengaluru,Fast,18,36.8,50,590,2025-03-14
E06,Hyderabad,Fast,7,28.4,40,455,2025-03-14
```

---

### 5. Result
The Python environment (`Python 3.11.9`, `pandas 2.2.3`, `matplotlib 3.10.3`, `seaborn 0.13.2`) is configured and verified, Tableau Public and Power BI Desktop setup steps are documented, and `EV_Charging_Sessions.csv` (`6` sessions, `8` columns) is created and ready for Set 1 experiments.
