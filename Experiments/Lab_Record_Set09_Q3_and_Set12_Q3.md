# DSA0602 — Professional Lab Record
## Hue & Palette Design Analysis: Set 9 (Q3) & Set 12 (Q3)

---

## Experiment 1 (Set 9 — Q3): Light vs. CO₂ Scatter Plot Using Seaborn `'colorblind'` Palette

### 1. Aim
To create a scatter plot of `Light_Lux` against `CO2_ppm` coloured by `Occupancy` using seaborn's `'colorblind'` palette, and to justify this hue choice for readers with colour-vision deficiency.

### 2. Dataset
Source: [`Set_09/datasets/Smart_Home_Sensors.csv`](Set_09/datasets/Smart_Home_Sensors.csv)

| Timestamp | Room | Light_Lux | CO2_ppm | Occupancy |
| :--- | :--- | :---: | :---: | :---: |
| 2025-05-01 08:00 | Living | 340 | 620 | 1 |
| 2025-05-01 12:00 | Living | 820 | 480 | 0 |
| 2025-05-01 18:00 | Bedroom | 150 | 750 | 1 |
| 2025-05-01 22:00 | Bedroom | 20 | 910 | 1 |
| 2025-05-02 08:00 | Kitchen | 410 | 680 | 1 |
| 2025-05-02 12:00 | Kitchen | 760 | 450 | 0 |

### 3. Theory & Algorithm
- **Colorblind-Safe Encoding**: Standard red–green palettes fail for readers with deuteranopia or protanopia (red–green colour blindness). Seaborn's `'colorblind'` palette is derived from the Okabe–Ito scheme, pairing blue and orange/amber hues that maintain strong luminance and chromatic contrast across all common colour-vision deficiencies.
- **Redundant Shape Encoding**: Mapping `style="Occupancy_Status"` in addition to `hue` ensures accessibility even in monochrome printouts.

**Algorithm**:
1. Load `Room`, `CO2_ppm`, `Light_Lux`, and `Occupancy` into a `pandas.DataFrame` and map `Occupancy` (`0`/`1`) to readable labels.
2. Plot `sns.scatterplot` with `hue="Occupancy_Status"`, `style="Occupancy_Status"`, and `palette="colorblind"`.
3. Annotate each point with its `Room` name, format axes/grid, and display with `plt.show()`.

### 4. Source Code
File: [`Set_09/codes/Set09_Exp03_Light_CO2_Colorblind.py`](Set_09/codes/Set09_Exp03_Light_CO2_Colorblind.py)

```python
# SET 9 - EXPERIMENT 3
# Aim: Create a scatter plot of Light_Lux against CO2_ppm coloured by Occupancy
#      using seaborn's 'colorblind' palette.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Room": ["Living","Living","Bedroom","Bedroom","Kitchen","Kitchen"],
    "CO2_ppm": [620,480,750,910,680,450],
    "Light_Lux": [340,820,150,20,410,760],
    "Occupancy": [1,0,1,1,1,0]
})
df["Occupancy_Status"] = df["Occupancy"].map({0: "Unoccupied (0)", 1: "Occupied (1)"})

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Light_Lux", y="CO2_ppm", hue="Occupancy_Status",
                style="Occupancy_Status", palette="colorblind", s=120)
for _, row in df.iterrows():
    plt.annotate(row["Room"], (row["Light_Lux"], row["CO2_ppm"]),
                 xytext=(6, 4), textcoords="offset points", fontsize=9)
plt.title("Light (Lux) vs CO2 (ppm) by Occupancy (Colorblind Palette)")
plt.xlabel("Light (Lux)")
plt.ylabel("CO2 (ppm)")
plt.legend(title="Occupancy")
plt.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(df[["Room", "Light_Lux", "CO2_ppm", "Occupancy"]].to_string(index=False))
```

### 5. Execution & Verified Output
**Command**:
```powershell
python Set_09/codes/Set09_Exp03_Light_CO2_Colorblind.py
```

**Console Output**:
```text
   Room  Light_Lux  CO2_ppm  Occupancy
 Living        340      620          1
 Living        820      480          0
Bedroom        150      750          1
Bedroom         20      910          1
Kitchen        410      680          1
Kitchen        760      450          0
```

**Output Plot**:
![Light vs CO2 by Occupancy](Set_09/outputs/Set09_Exp03_Light_CO2_Colorblind.png)

### 6. Hue Justification
- **Accessible Contrast**: Seaborn's `'colorblind'` palette pairs blue (`Occupied`) and orange (`Unoccupied`), which remain clearly distinguishable for readers with **deuteranopia**, **protanopia**, and **tritanopia**.
- **Redundant Cue**: Combining colour with distinct marker shapes (`o` vs `X`) guarantees zero ambiguity even when printed in greyscale.
- **Clear Pattern**: Occupied readings cluster at higher `CO2_ppm` (`620–910 ppm`) and lower/moderate light (`20–410 Lux`), while unoccupied midday readings sit at low `CO2_ppm` (`450–480 ppm`) and bright daylight (`760–820 Lux`).

---

## Experiment 2 (Set 12 — Q3): Horizontal Lollipop Chart of Streams Coloured by Genre (`'Set2'`)

### 1. Aim
To create a horizontal lollipop chart of `Streams_Mn` sorted in descending order and coloured by `Genre` using seaborn's `'Set2'` palette, to justify the hue choice, and to identify which audio features the top tracks share.

### 2. Dataset
Source: [`Set_12/datasets/Music_Streaming_Tracks.csv`](Set_12/datasets/Music_Streaming_Tracks.csv)

| Track_ID | Genre | Energy | Danceability | Streams_Mn |
| :--- | :--- | :---: | :---: | :---: |
| S02 | Hip-Hop | 0.68 | 0.85 | 410 |
| S01 | Pop | 0.72 | 0.80 | 320 |
| S05 | EDM | 0.92 | 0.75 | 280 |
| S03 | Rock | 0.88 | 0.52 | 150 |
| S06 | Indie | 0.45 | 0.60 | 90 |
| S04 | Classical | 0.20 | 0.25 | 25 |

### 3. Theory & Algorithm
- **Lollipop Chart**: Replaces thick bars with thin stems (`plt.hlines`) and circular endpoints, reducing visual clutter while preserving exact length encoding along a shared `x = 0` baseline.
- **Qualitative Hue Encoding (`'Set2'`)**: `Genre` is nominal (unordered), so a qualitative ColorBrewer palette (`Set2`) gives each genre a distinct hue of balanced saturation and brightness without implying an artificial numeric order.

**Algorithm**:
1. Load track metadata and sort by `Streams_Mn` ascending (so the highest value renders at the top of the horizontal chart).
2. Map each `Genre` to a colour from `sns.color_palette("Set2", len(df))`.
3. Draw horizontal stems and circular markers for each track, label exact `Streams_Mn` values, and display with `plt.show()`.

### 4. Source Code
File: [`Set_12/codes/Set12_Exp03_Streams_Lollipop.py`](Set_12/codes/Set12_Exp03_Streams_Lollipop.py)

```python
# SET 12 - EXPERIMENT 3
# Aim: Create a horizontal lollipop chart of Streams_Mn sorted in descending order,
#      coloured by Genre with the seaborn 'Set2' palette.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    "Track_ID": ["S01","S02","S03","S04","S05","S06"],
    "Genre": ["Pop","Hip-Hop","Rock","Classical","EDM","Indie"],
    "Energy": [0.72,0.68,0.88,0.20,0.92,0.45],
    "Danceability": [0.80,0.85,0.52,0.25,0.75,0.60],
    "Streams_Mn": [320,410,150,25,280,90]
}).sort_values("Streams_Mn", ascending=True)

palette = dict(zip(df["Genre"], sns.color_palette("Set2", len(df))))
labels = df["Track_ID"] + " (" + df["Genre"] + ")"

plt.figure(figsize=(8.5, 5))
for y, (_, row) in enumerate(df.iterrows()):
    c = palette[row["Genre"]]
    plt.hlines(y=y, xmin=0, xmax=row["Streams_Mn"], color=c, linewidth=3)
    plt.plot(row["Streams_Mn"], y, "o", color=c, markersize=10)
    plt.text(row["Streams_Mn"] + 8, y, f"{row['Streams_Mn']} Mn", va="center", fontsize=9)

plt.yticks(range(len(df)), labels)
plt.xlim(0, 470)
plt.xlabel("Streams (Millions)")
plt.title("Streams by Track & Genre (Lollipop Chart)")
plt.grid(axis="x", linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(df.sort_values("Streams_Mn", ascending=False).to_string(index=False))
```

### 5. Execution & Verified Output
**Command**:
```powershell
python Set_12/codes/Set12_Exp03_Streams_Lollipop.py
```

**Console Output**:
```text
Track_ID     Genre  Energy  Danceability  Streams_Mn
     S02   Hip-Hop    0.68          0.85         410
     S01       Pop    0.72          0.80         320
     S05       EDM    0.92          0.75         280
     S03      Rock    0.88          0.52         150
     S06     Indie    0.45          0.60          90
     S04 Classical    0.20          0.25          25
```

**Output Plot**:
![Streams Lollipop Chart](Set_12/outputs/Set12_Exp03_Streams_Lollipop.png)

### 6. Hue Justification & Top-Track Audio Features
- **Why `'Set2'` Is Appropriate**: `Genre` is a nominal category with 6 distinct classes; ColorBrewer `'Set2'` provides 6 soft, well-separated qualitative hues with equal visual weight, avoiding the false ordering of sequential/diverging palettes and keeping thin lollipop stems readable.
- **Shared Audio Features of Top Tracks**: The top 3 streamed tracks (`Hip-Hop 410 Mn`, `Pop 320 Mn`, `EDM 280 Mn`) all share **high Danceability (`0.75–0.85`)** and **high Energy (`0.68–0.92`)**, whereas lower-streamed `Indie` (`0.45` energy) and `Classical` (`0.20` energy, `0.25` danceability) score much lower on both.
