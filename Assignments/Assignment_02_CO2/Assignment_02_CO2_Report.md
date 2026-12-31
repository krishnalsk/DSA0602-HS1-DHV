# DSA06 — Assignment 2 (CO2): Types of Visualizations, Amounts & Distributions
**Name:** MADDIRALA BALAMURALI KRISHNA | **Register No.:** 192325015 | **Slot:** C  
**Title:** Amounts and Waiting Times: A Visual Review of the Outpatient Department of a District Government Hospital  
**Python Implementation:** [`Assignment_02_CO2_Solution.py`](Assignment_02_CO2_Solution.py)  
**PDF Submission:** [`Assignment_02_CO2_Submission.pdf`](Assignment_02_CO2_Submission.pdf)

---

## TASK 1 — Frame the Questions and Select the Techniques (4 Marks)
- **Audiences & Decisions**:
  - *Medical Superintendent*: Allocates doctors/counters across departments and monitors monthly waiting-time trends.
  - *Department Heads*: Balance Morning/Afternoon/Evening shift staffing and reduce long-tail waits.
  - *Registration Staff*: Open the right number of counters per day and 2-hour slot.
  - *Patients' Welfare Committee*: Audits fairness, extreme delays, and bimodal queues (e.g., Gynaecology).
- **Matched Questions (Q1–Q8) & Why Prior Reports Failed**:
  - Q1 → Sorted horizontal bar chart from zero (prior 3D bar started at 900, exaggerating differences).
  - Q2 → Grouped + 100% stacked bar charts (prior stacked bar hid evening shift baselines).
  - Q3 → Raw + row-normalised heatmaps (prior 36-cell plain table lacked colour encoding).
  - Q4 → Histogram + Silverman KDE + boxplot (prior single average hid skew and 124-min outlier).
  - Q5 → Small-multiples / violin plots (prior 4-bin histogram hid Gynaecology's bimodal split).
  - Q6 → Ridgeline plot + monthly summary table (prior single average masked seasonal shift).
  - Q7 → Directory of visualizations mapping (amounts, distributions, proportions, x–y, geo, network, temporal, multivariate).
  - Q8 → Integrated one-page OPD visual review.
- **Design Criteria**: (1) Every bar starts at zero; (2) Every wait-time view shows spread/outliers; (3) All ratios/shares use honest baselines; (4) Common bins/axes for multi-group comparison; (5) Colour-blind safe sequential/qualitative palettes.

---

## TASK 2 — Use the Directory of Visualizations (5 Marks)
- **Directory Classification (D1–D10)**:
  - `D1` (12 ward beds): **Amounts** → Sorted horizontal bar chart (avoid 3D pie).
  - `D2` (5,000 ages): **Distributions** → Histogram / KDE (avoid pie chart).
  - `D3` (12,000 payment types): **Proportions** → Single 100% stacked bar (`Free 62.0%`, `Insurance 28.0%`, `Paid 10.0%`); preferred over pie chart because linear length is judged more accurately than angles (though pie is familiar for 3 parts).
  - `D4` (800 age vs BP): **x–y Relationships** → Alpha-transparent / 2D density scatter (plain scatter overplots).
  - `D5` (14 taluks): **Geospatial Data** → Choropleth map (avoid unmapped table).
  - `D6` (9-dept referrals): **Network** → Chord / Sankey / directed graph (avoid overlapping pie).
  - `D7` (3-year daily visits): **Temporal** → Line chart + 7-day moving average (avoid 1,095 vertical bars).
  - `D8` (8 lab values × 400 patients): **Multivariate** → Correlation heatmap / PCA (`p(p-1)/2 = 28` distinct scatterplots in a full matrix, too cluttered).
  - `D9` (6-dept waits): **Multiple Distributions** → Sorted boxplots / violins / ridgelines (avoid mean-only bar chart).
  - `D10` (12-month dept share): **Proportions + Temporal** → 100% stacked area chart (`task02_d10_monthly_share.png`).

![Task 2 D10 Monthly Share](outputs/task02_d10_monthly_share.png)

---

## TASK 3 — Build the Bar Plots (5 Marks)
- **Table 3 Totals & Shares** (`Total = 14,750` visits; 12 cm axis 0–5,000 → `bar_len = 12 * v / 5000`):
  - `General Medicine`: `4,820` (`32.68%`, `11.57 cm`) | `Paediatrics`: `2,310` (`15.66%`, `5.54 cm`) | `Gynaecology`: `2,050` (`13.90%`, `4.92 cm`) | `Orthopaedics`: `1,890` (`12.81%`, `4.54 cm`) | `Ophthalmology`: `1,460` (`9.90%`, `3.50 cm`) | `Dermatology`: `1,240` (`8.41%`, `2.98 cm`) | `ENT`: `980` (`6.64%`, `2.35 cm`).
- **Truncated-Axis Exaggeration**: True ratio `4820 / 980 = 4.92`. Starting at `900` gives `(4820 - 900) / (980 - 900) = 3920 / 80 = 49.00` → **`9.96×` exaggeration**!
- **Design Rules**: Bars encode value by *length*, so they must start at 0; horizontal bars fit long department names cleanly; sorting by value makes ranking effortless.

![Task 3 OPD Horizontal Bars](outputs/task03_opd_horizontal_bars.png)

---

## TASK 4 — Compare Grouped and Stacked Bars (4 Marks)
- **Table 4 Shift Shares & Evening Baselines**:
  - `General Medicine (4,820)`: `60.17%` Morning, `27.39%` Afternoon, `12.45%` Evening (baseline = `4,220`).
  - `Paediatrics (2,310)`: `49.78%` Morning, `32.90%` Afternoon, **`17.32%` Evening (highest evening share)** (baseline = `1,910`).
  - `Orthopaedics (1,890)`: `58.20%` Morning, `31.22%` Afternoon, `10.58%` Evening (baseline = `1,690`).
  - `Gynaecology (2,050)`: `60.49%` Morning, `29.76%` Afternoon, `9.76%` Evening (baseline = `1,850`).
- **Comparison**: **100% stacked bar** answers Q2 ("differ in evening share") best; **grouped bars** compare absolute shift counts best; **Afternoon** is hardest to compare in a stacked bar because its baseline shifts per department; **small multiples** beat both when there are >4–5 categories or shifts.

![Task 4 Grouped and Stacked Bars](outputs/task04_shift_grouped_stacked.png)

---

## TASK 5 — Create the Dot Plot (4 Marks)
- **12 cm Dot Axis (800 to 5,000)**: `pos = 12 * (v - 800) / 4200` → `GenMed 11.49 cm`, `Paed 4.31 cm`, `Gyn 3.57 cm`, `Ortho 3.11 cm`, `Ophth 1.89 cm`, `Derm 1.26 cm`, `ENT 0.51 cm`. Dot plots encode by *position*, not bar length, so non-zero limits are valid.
- **Dumbbell Changes (Last Month → Current)**: `GenMed +210 (+4.56%)`, `Paed -170 (-6.85%)`, `Gyn +40 (+1.99%)`, `Ortho +70 (+3.85%)`, `Ophth -60 (-3.95%)`, `Derm +50 (+4.20%)`, `ENT -70 (-6.67%)`.
- **Advantages**: Less ink/clutter and easy paired comparison (`dumbbell`); bar chart is still better when comparing exact ratios from zero.

![Task 5 Cleveland and Dumbbell](outputs/task05_cleveland_and_dumbbell.png)

---

## TASK 6 — Construct the Heatmap (5 Marks)
- **Table 5 Totals**: `Grand Total = 2,261`. **Busiest Day**: `Mon (450)`. **Busiest Slot**: `10-12 (708)`. **Busiest Cell**: `Mon 10-12 (140)`.
- **Normalised Colour Positions** `t = (v - 12) / 128`: `Mon 10-12 (140) -> 1.000`, `Wed 14-16 (50) -> 0.297`, `Fri 16-18 (44) -> 0.250`, `Sat 18-20 (12) -> 0.000`.
- **Row-Normalised Insight**: Saturday's `10-12` share is **`32.14%`** (`90/280`), actually **higher** than Monday's **`31.11%`** (`140/450`)—the raw heatmap hides that Saturday's relative morning concentration is just as sharp.
- **Staffing Counters (`ceil(arrivals / 30)`)**: `Mon 10-12` & `Thu 10-12` require **5 counters**; `Tue/Wed/Fri 10-12` require **4**; `18-20` needs **1** counter daily.

![Task 6 Heatmaps](outputs/task06_arrivals_heatmaps.png)

---

## TASK 7 — Visualize a Single Distribution: Histograms & Density Plots (5 Marks)
- **Table 6 Summary (`n = 30`)**: `mean = 45.80`, `median = 41.00`, `SD (n-1) = 22.76`, `Q1 = 31.50`, `Q3 = 54.25`, `IQR = 22.75`, `skewness = +1.470` (right-skewed → **median & IQR** are fairer than mean & SD).
- **Bin Counts**: Width 10 (`0–10..120–130`): `[0, 2, 4, 8, 6, 4, 2, 2, 1, 0, 0, 0, 1]`; Width 20: `[2, 12, 10, 4, 1, 0, 1]`.
- **Rules & KDE**: Sturges $k = 1 + \log_2(30) = \mathbf{5.91}$ (~6 bins); Freedman–Diaconis width = $2(22.75)(30^{-1/3}) = \mathbf{14.64\text{ min}}$; Silverman bandwidth $h = 0.9 \min(22.76, 22.75/1.34) (30^{-1/5}) = \mathbf{7.74\text{ min}}$.
  - Estimated Gaussian KDE density: **$f(40) = 0.02184$**, **$f(100) = 0.00031$**.
- **Boundary Artefact**: Unbounded Gaussian KDE spills slightly below `0 min`, falsely suggesting negative waiting times.

![Task 7 Histograms and KDE](outputs/task07_genmed_hist_kde.png)

---

## TASK 8 — Visualize Multiple Distributions Simultaneously (4 Marks)
- **Table 7 Summary (bins `0–10..70–80`)**:
  - `Paediatrics`: `mean = 21.20`, `sd = 11.48`, bins `[1, 7, 5, 1, 0, 1, 0, 0]`
  - `Orthopaedics`: `mean = 45.33`, `sd = 14.75`, bins `[0, 0, 2, 3, 4, 3, 2, 1]`
  - `Gynaecology`: `mean = 35.60`, `sd = 20.66`, bins `[0, 6, 1, 0, 2, 4, 2, 0]` (**bimodal!**)
- **Best View**: **Small multiples** (shared x-axis) answers Q5 cleanly without occlusion, whereas stacked histograms distort upper layers and comparing only the 3 means (`35.60`) hides Gynaecology's two distinct groups (`10–20 min` routine vs `45–62 min` specialist).

![Task 8 Multi-Distribution Views](outputs/task08_multi_dist_views.png)

---

## TASK 9 — Compare Distributions with Boxplots (5 Marks)
- **Five-Number Summaries & Outliers**:
  - `Paediatrics`: `min=8, Q1=14.50, med=19.00, Q3=24.50, max=55, IQR=10.00, fences=[-0.50, 39.50]`, **Outlier: `[55]`**
  - `Orthopaedics`: `min=20, Q1=36.00, med=45.00, Q3=55.00, max=72, IQR=19.00, fences=[7.50, 83.50]`, Outliers: `[]`
  - `Gynaecology`: `min=10, Q1=15.50, med=45.00, Q3=53.50, max=62, IQR=38.00, fences=[-41.50, 110.50]`, Outliers: `[]`
  - `GenMed (Table 6)`: `min=12, Q1=31.50, med=41.00, Q3=54.25, max=124, IQR=22.75, fences=[-2.62, 88.38]`, **Outlier: `[124]`**
- **Gynaecology Boxplot Insight**: `median = 45.00` sits inside a wide IQR (`38.00`), yet almost no patients actually wait near 30–40 min—showing a boxplot's weakness at hiding **bimodality**.

![Task 9 Boxplots](outputs/task09_dept_boxplots_points.png)

---

## TASK 10 — Design the Violin and Ridgeline Views (5 Marks)
- **`cut=0` & Gynaecology Violin**: `cut=0` clips the KDE at `[min, max]` so densities never extend past observed waits; the Gynaecology violin visibly pinches at ~28 min and swells into two lobes (`15 min` & `52 min`) that the boxplot hid.
- **Table 8 Monthly Summary**:
  - `January`: `med=31.5, Q1=25.00, Q3=39.00, mean=32.9, >45 min=1`
  - `April`: `med=36.5, Q1=29.00, Q3=45.75, mean=38.2, >45 min=3`
  - `October`: `med=39.5, Q1=31.25, Q3=48.75, mean=41.3, >45 min=3`
  - `July`: `med=48.0, Q1=39.00, Q3=58.75, mean=50.1, >45 min=6`
  - **Order by median**: `Jan (31.5) < Apr (36.5) < Oct (39.5) < Jul (48.0)`; `Jan -> Jul` median rose **`+16.5 min (+52.4%)`**.
- **Violin vs Ridgeline**: Violins are best for compact side-by-side comparison of 2–6 groups; ridgelines excel for ordered/temporal series (months), though excessive ridge overlap obscures lower peaks.

![Task 10a Violin](outputs/task10_violin_cut0.png)
![Task 10b Ridgeline](outputs/task10_ridgeline.png)

---

## TASK 11 — Integrate, Revise and Defend the Review (4 Marks)
- **Changed Requirement (40 depts, 365×24 arrivals, 250,000 waits)**:
  - `365 × 24 = 8,760` heatmap cells (too dense for a single matrix → aggregate to **Day-of-Week × Hour** or **Month × Hour**).
  - Average waits/dept = `250,000 / 40 = 6,250` (raw stripplot overplots → use **boxplots/violins** or **ridgelines**).
  - Height/dept in 15 cm dot plot = `150 / 40 = 3.75 mm/dept` (readable with sorted dot plot highlighting Top 10).

![Task 11 Redesigned 40-Dept Dot Plot](outputs/task11_redesigned_40_depts.png)
