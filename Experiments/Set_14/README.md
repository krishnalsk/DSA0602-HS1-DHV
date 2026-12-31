# Set 14 — Network Intrusion and Cybersecurity Logs

## Setup & Instructions
1. **Install required libraries** (if not already installed):
   ```powershell
   python -m pip install pandas matplotlib seaborn networkx
   ```
2. **Dataset**: [`datasets/Network_Intrusion_Logs.csv`](datasets/Network_Intrusion_Logs.csv) (6 intrusion logs `L01`–`L06`).
3. **Run Python Experiments in IDLE**:
   - Open Python IDLE (`File > Open`) and select any script in `codes/`.
   - Press `F5` (`Run Module`) to view the plot and shell output.

---

## Experiments

### Experiment 1: Packets vs. Bytes_KB (Log10 Axes)
- **Aim**: Plot `Packets` against `Bytes_KB` on `log10` axes with `seaborn.scatterplot(hue='Attack_Type')`, and explain why log axes are needed for traffic volumes.
- **Code**: [`codes/Set14_Exp01_Packets_Bytes_LogLog.py`](codes/Set14_Exp01_Packets_Bytes_LogLog.py)
- **Run Command**: `python codes/Set14_Exp01_Packets_Bytes_LogLog.py`
- **Why Log Axes Are Needed**: `Packets` spans nearly 3 orders of magnitude (`120` for `Phishing` to `52,000` for `DDoS`) and `Bytes_KB` spans `45` to `8,200 KB`; on linear axes, `Phishing`, `SQL Injection`, `Malware`, and `Brute Force` would crowd near `(0, 0)`.
- **Output**:
  ![Packets vs Bytes Log10](outputs/Set14_Exp01_Packets_Bytes_LogLog.png)

---

### Experiment 2: Attack Type to Defence Layer Network (NetworkX)
- **Aim**: Build a NetworkX graph linking each `Attack_Type` node to its `Detected_By` node, with edge width proportional to `Severity`, drawn with a spring layout, and identify the most critical defence layer.
- **Code**: [`codes/Set14_Exp02_Attack_Defence_Network.py`](codes/Set14_Exp02_Attack_Defence_Network.py)
- **Run Command**: `python codes/Set14_Exp02_Attack_Defence_Network.py`
- **Verified Console Output**:
  ```text
    Attack_Type  Detected_By  Severity
    Brute Force          IDS         3
           DDoS     Firewall        10
        Malware    Antivirus         4
       Phishing Email Filter         3
  SQL Injection          WAF         4
  ```
- **Most Critical Defence Layer**: **`Firewall`** (total severity **`10`** across two `DDoS` attacks `L01` and `L06`), followed by `Antivirus` and `WAF` (severity `4` each).
- **Output**:
  ![Attack Defence Network](outputs/Set14_Exp02_Attack_Defence_Network.png)

---

### Experiment 3: Severity Heatmap (`Attack_Type x Target_Server`)
- **Aim**: Reshape with `pandas.pivot_table()` and create a heatmap of `Severity` for `Attack_Type x Target_Server` with the `'Reds'` colormap and annotated values.
- **Code**: [`codes/Set14_Exp03_Severity_Pivot_Heatmap.py`](codes/Set14_Exp03_Severity_Pivot_Heatmap.py)
- **Run Command**: `python codes/Set14_Exp03_Severity_Pivot_Heatmap.py`
- **Most Severe Server**: **`Web`** faces the highest severity (**`5`** from `DDoS`), followed by **`Database`** (severity **`4`** from both `Malware` and `SQL Injection`).
- **Output**:
  ![Severity Pivot Heatmap](outputs/Set14_Exp03_Severity_Pivot_Heatmap.png)

---

### Experiment 4: Tableau Attacks by Type, Bytes Treemap & Security Dashboard
- **Aim**: Import `Network_Intrusion_Logs.csv` into Tableau, create a bar chart of attack counts by `Attack_Type`, a treemap of `Bytes_KB` by `Target_Server`, and a `Severity` filter.
- **Interpretation**: `Web` absorbs `15,800 KB` (`90%` of malicious traffic volume) via `DDoS`, while `Database` faces high-severity targeted intrusions (`Malware`, `SQL Injection`).
