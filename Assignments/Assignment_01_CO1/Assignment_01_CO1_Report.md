# DSA06 — Assignment 1 (CO1): Aesthetics, Axes and Colour
**Name:** MADDIRALA BALAMURALI KRISHNA | **Register No.:** 192325015 | **Slot:** ______  
**Title:** Redesigning the Monthly Market Bulletin of a State Agricultural Marketing Board  
**Python Implementation:** [`Assignment_01_CO1_Solution.py`](Assignment_01_CO1_Solution.py)  
**PDF Submission:** [`Assignment_01_CO1_Submission.pdf`](Assignment_01_CO1_Submission.pdf)

---

## TASK 1 — Frame the Questions and Select the Techniques (4 Marks)

### 1.1 Requirements Summary
- **Audiences & Decisions**:
  - *Farmers (mobile phones)*: Check where modal prices are highest/lowest and whether prices rose or fell to decide where/when to sell.
  - *Traders*: Compare market arrivals (volume) and quality grades across markets to plan procurement.
  - *District Officers*: Identify districts/markets needing intervention (sharp price drops, zero arrivals, or low-grade stock).
  - *The Board*: Monitor seasonal rainfall impact, regional price inflation, and overall market health.
- **Constraints**: Small mobile screens (~9 cm wide), black-and-white notice-board printing, and colour-vision deficiency (deuteranopia/protanopia).

### 1.2 Matched Questions, Techniques & Why Prior Charts Failed
| Q# | Technique from Unit 1 | Why Earlier Bulletin Chart Failed |
| :--- | :--- | :--- |
| Q1 | Variable classification & aesthetic mapping | Mapped variables arbitrarily without checking continuous vs. discrete suitability. |
| Q2 | Linear/area-true scales with explicit guides (axes + legends) | Bubble *radius* followed arrivals (distorting area by $r^2$), and legends lacked readable breaks. |
| Q3 | 1:1 Cartesian scatterplot with `y = x` reference line | Different axis scales or bar charts obscured which markets rose vs. fell. |
| Q4 | Nonlinear `log10` (or `sqrt`) axis | Linear axis squeezed 9 of 10 markets into the first 1.7 cm corner. |
| Q5 | Polar coordinates (sqrt-radius rainfall bar + wind rose) | Pie chart split Dec and Jan apart and encoded value by angle/linear radius poorly. |
| Q6 | Colour-blind safe qualitative palette + redundant shape | Red and green lines were indistinguishable to deuteranopic/protanopic readers. |
| Q7 | Symmetric diverging scale (`RdBu_r`, `vcenter=0`) | Rainbow colour scale had non-monotonic lightness and false boundaries. |
| Q8 | Single accent highlight (`#9E3B00`) + muted grey context + direct labels | Multiple bright colours failed in B&W print and hid the market needing attention. |

### 1.3 Enquiry Questions & Acceptance Criteria
- **Enquiry Questions**: (1) Which market offers the highest modal price for Grade A produce? (2) Why did M10 record zero arrivals? (3) How strongly does Oct–Nov monsoon rainfall lead arrivals/prices? (4) Which districts experienced >15% price swings?
- **Design Acceptance Criteria**: (1) Every legend/axis can be read back to an exact value; (2) No channel uses colour as the sole cue; (3) All text/graphical marks achieve $\ge 3:1$ contrast (text $\ge 4.5:1$); (4) Every view survives grayscale printing (`Y` distinct); (5) Scales use area-proportional sizing and honest zero/symmetric baselines.

### 1.4 Decision Table
| Data Situation | Recommended Aesthetic / Scale | Choice to Avoid |
| :--- | :--- | :--- |
| 6 nominal crop groups | Okabe–Ito qualitative palette + shape/label | Red–green rainbow or >7 colours |
| Skewed arrivals (45 to 52,000 t) | `log10` axis (or `sqrt` if 0 must be plotted) | Unscaled linear axis |
| Price change (-18% to +25%) | Symmetric diverging `RdBu_r` (`vcenter=0`) | Rainbow / asymmetric limits |
| Highlighting 1 target market | 1 dark accent (`#9E3B00`) + `#BBBBBB` context | Multi-colour legend |

---

## TASK 2 — Classify the Data and Map It onto Aesthetics (5 Marks)

### 2.1 Variable Classification (Table 2)
| Variable | Classification | Aesthetic Suitability (Can / Cannot) |
| :--- | :--- | :--- |
| Market | Qualitative nominal | **Can**: Position (axis), shape, direct label. **Cannot**: Continuous size/sequential luminance (implies rank). |
| District | Qualitative nominal | **Can**: Position, qualitative hue. **Cannot**: Continuous length/luminance. |
| Crop group | Qualitative nominal | **Can**: Qualitative hue, shape, facets. **Cannot**: Sequential/diverging scale. |
| Quality grade | Qualitative ordinal (`A > B > C`) | **Can**: Ordered position, ordered shape/luminance. **Cannot**: Unordered rainbow hue. |
| Month | Cyclic ordinal / date | **Can**: Position (Cartesian or polar angle). **Cannot**: Unordered nominal hue. |
| Date of record | Date / time | **Can**: Position along time axis. **Cannot**: Size or shape. |
| Arrivals | Quantitative continuous (`>= 0`) | **Can**: Position, length, **area** ($s$). **Cannot**: Shape, line type. |
| Modal price | Quantitative continuous | **Can**: Position, length, sequential colour. **Cannot**: Shape, line type. |
| Price change | Quantitative continuous (signed) | **Can**: Position, diverging colour (`vcenter=0`). **Cannot**: Unordered hue. |
| Organic certified | Qualitative nominal (binary) | **Can**: Shape, hue (2-class), line style. **Cannot**: Continuous size. |
| Market rank | Qualitative ordinal (`1..10`) | **Can**: Ordered position, sequential luminance. **Cannot**: Area/nominal hue. |
| Temperature | Quantitative continuous (interval) | **Can**: Position, sequential/diverging colour. **Cannot**: Area (no true zero in °C). |
| Wind direction | Quantitative continuous (cyclic, 0–359°) | **Can**: Polar angle ($\theta$). **Cannot**: Linear length (359° and 0° are adjacent). |
| Officer remark | Free text | **Can**: Annotation / tooltip / table note. **Cannot**: Visual scale (size/colour/position). |

*Three hardest cases*: **Market rank** is *ordinal* (gaps between ranks are not equal tonnes); **Wind direction** is *cyclic continuous* ($0^\circ \equiv 360^\circ$); **Arrivals = 0** is *continuous ratio* with a valid zero, which breaks $\log_{10}(0)$ and requires `sqrt` or a separate annotation.

### 2.2 Five-Variable Chart (Table 3)
Mapping: `Modal_price` → x-position; `sqrt(Arrivals_t)` → y-position & bubble area (`s`); `Crop_group` → Okabe–Ito hue; `Grade` → marker shape (`A: o`, `B: s`, `C: ^`); `Market` → direct text label.  
**Accuracy**: Position (`Modal_price`, `sqrt(Arrivals)`) is decoded most accurately; bubble area (`s`) and colour/shape are decoded less accurately for exact values.

![Task 2 Five Variable Chart](outputs/task02_five_variable_chart.png)

---

## TASK 3 — Build the Scales That Map Data Values onto Aesthetics (5 Marks)

- **Linear Price Scale** ($L = 15\text{ cm}$, $v_{\min} = 0$, $v_{\max} = 16000$): $\text{pos} = 15 \times \frac{v}{16000}$
  - `M1 (1,850)`: **$1.7344\text{ cm}$** | `M5 (12,500)`: **$11.7188\text{ cm}$** | `M8 (15,800)`: **$14.8125\text{ cm}$**
  - Price at $9.0\text{ cm}$: $v = 0 + \frac{9}{15} \times 16000 = \mathbf{9,600.0\text{ Rs/q}}$.
- **Area-True Radii** ($r_{\max} = 1.0\text{ cm}$ for `M1 = 52,000 t`, $r = 1.0 \times \sqrt{v / 52000}$):
  - `M4 (2,600 t)`: **$0.2236\text{ cm}$** (vs linear-radius trap $0.0500\text{ cm}$ → **$20.0\times$ too small in area!**)
  - `M5 (950 t)`: **$0.1352\text{ cm}$** | `M7 (120 t)`: **$0.0480\text{ cm}$**
- **Discrete Scales**: `Grade` → `{"A": "o", "B": "s", "C": "^"}`; `Crop_group` → Okabe–Ito 6-hue dictionary. A scale must be one-to-one so every value maps unambiguously, and needs a guide (axis/legend) so readers can invert the mapping.
- **Matplotlib `s=` vs Seaborn `sizes=(min, max)`**: `ax.scatter(..., s=...)` maps `s` directly to **area in points²**, keeping area proportional to data; seaborn's `sizes=(min, max)` shifts the minimum to `min` (> 0), breaking zero-anchored proportionality unless `min=0` or `size_norm` is set carefully.

![Task 3 Scaled Bubble Chart](outputs/task03_scaled_bubble_chart.png)

---

## TASK 4 — Choose the Cartesian Coordinates and Aspect Ratio (5 Marks)

- **Tomato 2025 vs 2024 (Table 4)**: Limits $10\text{ to }50\text{ Rs/kg}$ at $0.2\text{ cm/Rs}$ → panel size = $40 \times 0.2 = \mathbf{8.0\text{ cm} \times 8.0\text{ cm}}$.
  - **Counts**: **5 above** (`K1 +27.27%`, `K3 +44.44%`, `K4 +7.32%`, `K6 +40.00%`, `K7 +30.00%`), **1 on** `y = x` (`K8 0.00%`), **2 below** (`K2 -11.43%`, `K5 -7.41%`). Equal scales make the $45^\circ$ `y = x` line an exact "no-change" boundary.
- **Onion 2025 Aspect Ratio (Table 5)**: $\Delta x = 12 / 11 = 1.0909\text{ cm/month}$. Steepest rise: `Sep→Oct (+16 Rs)`; steepest fall: `Nov→Dec (-16 Rs)`.
  - Height **$4\text{ cm}$** ($0.0667\text{ cm/Rs}$): steepest rise = **$+44.36^\circ$**, steepest fall = **$-44.36^\circ$** (ideal banking-to-45°!).
  - Height **$12\text{ cm}$** ($0.2000\text{ cm/Rs}$): steepest rise = **$+71.18^\circ$**, steepest fall = **$-71.18^\circ$** (visually exaggerates volatility).
  - **Recommendation**: Use the **12 cm × 4 cm** (3:1) aspect ratio; x (months) and y (Rs/kg) have different physical units and should not share a 1:1 scale.

![Tomato Equal Axes](outputs/task04_tomato_equal_axes.png)
![Onion Aspect Ratio](outputs/task04_onion_aspect_ratio.png)

---

## TASK 5 — Apply Nonlinear Axes (4 Marks)

- **12 cm Log Axis** (10 to 100,000 t → 4 decades at 3 cm/decade): `pos_log = 3 * (log10(v) - 1)`.
  - **Crowding in first 1 cm**: Linear axis puts **7 of 10 markets** (`M4, M5, M6, M7, M8, M9, M10`) in the first 1 cm! Square-root axis reduces this to **3 markets** (`M7, M8, M10`).
  - **Equal-ratio property**: `120 t → 3.238 cm`, `1,200 t → 6.238 cm`, `12,000 t → 9.238 cm` (every $\times 10$ adds exactly $+3.000\text{ cm}$).
  - **Handling `M10 = 0 t`**: $\log_{10}(0)$ is undefined. Honest options: (1) plot non-zero markets on the log axis and note `M10 = 0 t` explicitly in the caption/callout, or (2) use a **square-root axis** (`0` plots cleanly at `0.000 cm`), which is preferred whenever zeros must appear on the same axis.

![Arrivals Log Axis](outputs/task05_arrivals_log_axis.png)

---

## TASK 6 — Use Polar Coordinates for Cyclic Data (4 Marks)

- **October Rainfall Bar** (`280 mm`, max `350 mm = 6 cm`): $r = 6 \times \frac{280}{350} = \mathbf{4.80\text{ cm}}$; $\theta = (10 - 0.5) \times 30^\circ = \mathbf{285.0^\circ\text{ CW from N}}$; tip $(x, y) = (4.80 \sin 285^\circ, 4.80 \cos 285^\circ) = \mathbf{(-4.636, 1.242)\text{ cm}}$.
- **Nov vs Aug Area Distortion**: Rainfall ratio = $350 / 110 = \mathbf{3.182}$, but wedge area ratio with linear radius = $3.182^2 = \mathbf{10.12\times}$! Using $r \propto \sqrt{\text{Rainfall}}$ fixes wedge area proportionality.
- **Wind Rose (Table 7)**: Prevailing direction = **NE (22%)**; combined share from `{N, NE, E}` = $8 + 22 + 18 = \mathbf{48\%}$.
- **Polar vs Cartesian**: Polar shows the continuous Dec→Jan wrap-around better, while Cartesian bar charts allow much more accurate bar-height comparison.

![Polar Rainfall and Wind Rose](outputs/task06_rainfall_polar_windrose.png)

---

## TASK 7 — Use Colour as a Tool to Distinguish (5 Marks)

- **Table 8 Luminance & Contrast vs White**:
  - Below `3:1` graphical threshold: **Fruits** (`#4DAF4A`, `CR = 2.78:1`), **Cereals** (`#FF7F00`, `CR = 2.53:1`), and **Flowers** (`#FFFF33`, `CR = 1.07:1` — nearly invisible!).
  - **Deuteranopia confusions**: `Vegetables` vs `Fruits` (`1.33:1`) and `Vegetables` vs `Cereals` (`1.73:1`) collapse into muddy olive/yellow-brown.
- **Revised Okabe–Ito Palette + Redundant Cue**: Replaced red/green/yellow with Okabe–Ito hues (`#0072B2`, `#009E73`, `#CC79A7`, `#E69F00`, `#D55E00`, `#56B4E9`) and paired with marker shapes (`o`, `s`, `^`) / direct labels.
- **15 Crop Groups**: Human vision cannot reliably separate 15 hues; use **small multiples (facets)** or direct labels on a sorted dot plot instead of a 15-colour legend.

![Revised Qualitative Palette](outputs/task07_qualitative_palette_revised.png)

---

## TASK 8 — Use Colour to Represent Data Values (4 Marks)

- **Diverging Normalised Positions** $t = (v + 25) / 50$: `Salem (-18.0%) -> 0.140`, `Erode (-11.6%) -> 0.268`, `Coimbatore (-6.8%) -> 0.364`, `Tirunelveli (-2.2%) -> 0.456`, `Thanjavur (+0.4%) -> 0.508`, `Madurai (+3.1%) -> 0.562`, `Tiruchirappalli (+7.5%) -> 0.650`, `Chennai (+12.4%) -> 0.748`, `Dindigul (+16.9%) -> 0.838`, `Vellore (+25.0%) -> 1.000`.
- **5-Class Counts** `[-25,-15), [-15,-5), [-5,5), [5,15), [15,25]`: **`1, 2, 3, 2, 2`**. Asymmetric limits (`-18 to +25`) without `vcenter=0` shift white/neutral away from `0%`, making `0%` look slightly negative.
- **Arrivals Colour Scale**: `log10(Arrivals)` is better than raw arrivals because 8 of 10 markets (`45–7,400 t`) would otherwise collapse into the same lightest bin.
- **Why Rainbow Misleads**: Non-monotonic lightness creates false visual edges. Fixed with `RdBu_r` + `TwoSlopeNorm(vmin=-25, vcenter=0, vmax=25)`.

![Price Change Diverging](outputs/task08_price_change_diverging.png)

---

## TASK 9 — Use Colour as a Tool to Highlight (5 Marks)

- **Contrast Ratios (Table 11)**: `Highlight #D55E00 vs White = 3.87:1` (Pass $\ge 3:1$); `Text #333333 vs White = 12.63:1` (Pass); `Context #BBBBBB vs White = 1.92:1` (below 3:1 — acceptable for *background context* bars if labeled, or darken to `#767676` if strict); `Highlight vs Context = 2.01:1`.
- **B&W Print Fix**: Grayscale $Y(\text{#D55E00}) = 118.9$ vs $Y(\text{#BBBBBB}) = 187.0$. Darkening the highlight to **`#9E3B00`** drops $Y$ to **`81.9`** (`CR vs white = 6.82:1`), ensuring crisp pop in B&W print alongside bold direct labels.
- **One-Accent Rule**: Highlighting 1 item creates instant pre-attentive focus; highlighting $\ge 3$ items recreates visual clutter. Direct labels eliminate eye-jumping to a legend.

![Highlight M5](outputs/task09_highlight_market_m5.png)

---

## TASK 10 — Choose and Test Effective Colour Palettes (5 Marks)

- **Monotonicity Check (Table 10)**:
  - `P1 (viridis)`: $L = [0.019, 0.088, 0.222, 0.445, 0.782]$, $Y = [30.5, 81.6, 110.4, 156.5, 215.5]$ → **Strictly Monotonic (B&W + CVD safe)**.
  - `P2 (rainbow)`: $L = [0.213, 0.928, 0.715, 0.787, 0.072]$, $Y = [76.2, 225.9, 149.7, 178.8, 29.1]$ → **Non-monotonic (fails B&W & CVD)**.
  - `P3 (Blues)`: $L = [0.897, 0.652, 0.383, 0.203, 0.083]$, $Y = [243.2, 209.1, 158.5, 112.5, 67.7]$ → **Strictly Monotonic (B&W + CVD safe)**.
- **`colorspacious` Deuteranomaly Simulation**: `P1 (viridis)` remains smoothly ordered from dark navy to bright yellow under severe deuteranomaly.

![Deuteranomaly Simulation](outputs/task10_palette_deuteranomaly_sim.png)

---

## TASK 11 — Integrate, Revise and Defend the Bulletin (4 Marks)

- **Changed Requirement (30 Districts, 15 Crop Groups, 9 cm Mobile, B&W Print)**:
  - **Height per district** in a 12 cm tall bar chart: $120\text{ mm} / 30 = \mathbf{4.0\text{ mm/district}}$ (tight but readable with a horizontal dot plot and `6.5 pt` labels).
  - **15 Crop Groups**: Qualitative palette cannot separate 15 groups cleanly (max ~6–8 hues); replace with **small multiples** or **top-5 + Other** grouping.
- **Trade-offs**: (1) `log10` axis hides `M10 = 0` unless annotated; (2) Okabe–Ito + B&W-safe `#9E3B00` trades bright saturation for universal legibility across mobile, CVD, and monochrome print.

![Redesigned 30-District Mobile/Print Component](outputs/task11_redesigned_30_districts.png)
