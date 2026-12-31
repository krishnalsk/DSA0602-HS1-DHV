"""
DSA06 - Assignment 2 (CO2): Types of Visualizations, Amounts & Distributions
A Visual Review of the Outpatient Department of a District Government Hospital
Complete Python solution for Tasks 2 through 11 (calculations + charts).
"""

import os
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import skew
import joypy

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUT_DIR, exist_ok=True)


# ---------------------------------------------------------------------------
# DATASETS (TABLES 3 TO 8)
# ---------------------------------------------------------------------------
table3 = pd.DataFrame({
    "Department": ["General Medicine", "Paediatrics", "Orthopaedics", "Gynaecology",
                   "ENT", "Dermatology", "Ophthalmology"],
    "Visits": [4820, 2310, 1890, 2050, 980, 1240, 1460],
    "Last_Month": [4610, 2480, 1820, 2010, 1050, 1190, 1520]
})

table4 = pd.DataFrame({
    "Department": ["General Medicine", "Paediatrics", "Orthopaedics", "Gynaecology"],
    "Morning": [2900, 1150, 1100, 1240],
    "Afternoon": [1320, 760, 590, 610],
    "Evening": [600, 400, 200, 200]
})

slots = ["8-10", "10-12", "12-14", "14-16", "16-18", "18-20"]
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
table5 = pd.DataFrame([
    [95, 140, 88, 60, 45, 22],
    [80, 120, 75, 52, 40, 18],
    [78, 118, 70, 50, 38, 20],
    [82, 125, 72, 55, 41, 19],
    [76, 115, 69, 49, 44, 25],
    [60, 90, 55, 35, 28, 12],
], index=days, columns=slots)

table6 = np.array([
    42, 25, 66, 31, 12, 50, 38, 85, 28, 47,
    35, 124, 22, 58, 40, 33, 71, 27, 45, 18,
    55, 30, 62, 39, 48, 34, 78, 43, 52, 36
])

table7 = {
    "Paediatrics":  [18, 12, 25, 8, 20, 15, 32, 10, 22, 55, 14, 19, 28, 16, 24],
    "Orthopaedics": [45, 30, 60, 38, 72, 20, 50, 42, 34, 57, 26, 66, 47, 40, 53],
    "Gynaecology":  [15, 50, 12, 58, 18, 45, 62, 10, 55, 20, 48, 13, 60, 16, 52],
}

table8 = {
    "January": [28, 45, 15, 33, 24, 58, 30, 40, 20, 36],
    "April":   [35, 18, 52, 28, 66, 42, 24, 38, 47, 32],
    "July":    [46, 25, 60, 38, 85, 50, 32, 55, 42, 68],
    "October": [38, 20, 50, 30, 72, 41, 26, 45, 35, 56],
}


# ---------------------------------------------------------------------------
# TASK 2: DIRECTORY OF VISUALIZATIONS + D3 + D10
# ---------------------------------------------------------------------------
def run_task2():
    print("=== TASK 2 CALCULATIONS ===")
    d3_total = 12000
    for lbl, v in [("Free", 7440), ("Insurance", 3360), ("Paid", 1200)]:
        print(f"D3 {lbl}: {v}/{d3_total} = {v/d3_total*100:.1f}%")
    print(f"D8 (p=8 variables) distinct scatterplots: {8*7//2}")

    # D10 sketch/chart: monthly share of OPD visits by department over 12 months (100% stacked area)
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    d10 = pd.DataFrame({
        "General Medicine": [32,33,31,32,34,35,33,32,31,32,33,34],
        "Paediatrics":      [16,15,16,15,15,16,17,18,17,16,15,15],
        "Gynaecology":      [14,14,14,14,14,13,13,14,14,14,14,14],
        "Orthopaedics":     [13,13,13,13,12,12,12,12,13,13,13,12],
        "Other 3 Depts":    [25,25,26,26,25,24,25,24,25,25,25,25],
    }, index=months)
    ax = d10.plot(kind="area", stacked=True, figsize=(9, 4.5), alpha=0.85,
                  color=["#0072B2", "#009E73", "#CC79A7", "#E69F00", "#999999"])
    ax.set_ylim(0, 100)
    ax.set_title("Task 2 (D10): Monthly OPD Share by Department (Proportions + Temporal)")
    ax.set_ylabel("Share of OPD Visits (%)")
    ax.set_xlabel("Month")
    ax.legend(loc="upper right", fontsize=8, ncol=2)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task02_d10_monthly_share.png"), dpi=150)
    plt.close("all")
    print()


# ---------------------------------------------------------------------------
# TASK 3: BAR PLOTS + TRUNCATED AXIS
# ---------------------------------------------------------------------------
def run_task3():
    print("=== TASK 3 CALCULATIONS ===")
    t3 = table3.copy()
    total = t3["Visits"].sum()
    t3["Share_pct"] = t3["Visits"] / total * 100
    t3["Bar_len_12cm"] = 12.0 * t3["Visits"] / 5000.0
    t3s = t3.sort_values("Visits", ascending=True)
    print(f"Total OPD Visits: {total}")
    print(t3.sort_values("Visits", ascending=False)[["Department", "Visits", "Share_pct", "Bar_len_12cm"]].round(2).to_string(index=False))

    true_ratio = 4820 / 980
    trunc_ratio = (4820 - 900) / (980 - 900)
    exag = trunc_ratio / true_ratio
    print(f"True ratio (GenMed:ENT): {true_ratio:.2f} | Truncated-at-900 ratio: {trunc_ratio:.2f} | Exaggeration: {exag:.2f}x\n")

    fig, ax = plt.subplots(figsize=(9, 4.8))
    bars = ax.barh(t3s["Department"], t3s["Visits"], color="#0072B2")
    ax.bar_label(bars, fmt="%d", padding=4, fontsize=9)
    ax.set_xlim(0, 5400)
    ax.set_xlabel("OPD Visits")
    ax.set_title("Task 3: Monthly OPD Visits by Department (Sorted, Zero Baseline)")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task03_opd_horizontal_bars.png"), dpi=150)
    plt.close("all")


# ---------------------------------------------------------------------------
# TASK 4: GROUPED, STACKED, AND 100% STACKED BARS
# ---------------------------------------------------------------------------
def run_task4():
    print("=== TASK 4 CALCULATIONS ===")
    t4 = table4.copy()
    t4["Total"] = t4[["Morning", "Afternoon", "Evening"]].sum(axis=1)
    for c in ["Morning", "Afternoon", "Evening"]:
        t4[f"{c}_pct"] = t4[c] / t4["Total"] * 100
    t4["Evening_baseline"] = t4["Morning"] + t4["Afternoon"]
    print(t4[["Department", "Total", "Morning_pct", "Afternoon_pct", "Evening_pct", "Evening_baseline"]].round(2).to_string(index=False))
    print()

    t4_idx = t4.set_index("Department")
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    t4_idx[["Morning", "Afternoon", "Evening"]].plot(kind="bar", ax=axes[0], color=["#0072B2", "#E69F00", "#D55E00"])
    axes[0].set_title("Grouped Bar Chart")
    axes[0].set_ylabel("Visits")
    axes[0].tick_params(axis="x", rotation=20)

    t4_idx[["Morning", "Afternoon", "Evening"]].plot(kind="bar", stacked=True, ax=axes[1], color=["#0072B2", "#E69F00", "#D55E00"])
    axes[1].set_title("Stacked Bar Chart")
    axes[1].tick_params(axis="x", rotation=20)

    t4_idx[["Morning_pct", "Afternoon_pct", "Evening_pct"]].plot(kind="bar", stacked=True, ax=axes[2], color=["#0072B2", "#E69F00", "#D55E00"], legend=False)
    axes[2].set_title("100% Stacked Bar Chart")
    axes[2].set_ylabel("Share (%)")
    axes[2].set_ylim(0, 100)
    axes[2].tick_params(axis="x", rotation=20)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task04_shift_grouped_stacked.png"), dpi=150)
    plt.close("all")


# ---------------------------------------------------------------------------
# TASK 5: CLEVELAND DOT PLOT & DUMBBELL PLOT
# ---------------------------------------------------------------------------
def run_task5():
    print("=== TASK 5 CALCULATIONS ===")
    t5 = table3.copy()
    t5["Dot_pos_cm"] = 12.0 * (t5["Visits"] - 800.0) / (5000.0 - 800.0)
    t5["Change"] = t5["Visits"] - t5["Last_Month"]
    t5["Pct_change"] = t5["Change"] / t5["Last_Month"] * 100
    print(t5.sort_values("Visits", ascending=False)[["Department", "Last_Month", "Visits", "Dot_pos_cm", "Change", "Pct_change"]].round(2).to_string(index=False))
    print()

    t5s = t5.sort_values("Visits", ascending=True)
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
    axes[0].hlines(t5s["Department"], 800, t5s["Visits"], color="#BBBBBB", linewidth=1.8)
    axes[0].plot(t5s["Visits"], t5s["Department"], "o", color="#0072B2", markersize=8)
    axes[0].set_xlim(800, 5000)
    axes[0].set_title("Cleveland Dot Plot (800 to 5,000)")
    axes[0].set_xlabel("Visits")
    axes[0].grid(axis="x", linestyle=":", alpha=0.4)

    axes[1].hlines(t5s["Department"], t5s["Last_Month"], t5s["Visits"], color="#888888", linewidth=2)
    axes[1].scatter(t5s["Last_Month"], t5s["Department"], color="#999999", s=70, label="Last Month", zorder=3)
    axes[1].scatter(t5s["Visits"], t5s["Department"], color="#D55E00", s=70, label="Current Month", zorder=4)
    axes[1].set_title("Dumbbell Plot: Last Month vs Current")
    axes[1].set_xlabel("Visits")
    axes[1].legend(loc="lower right")
    axes[1].grid(axis="x", linestyle=":", alpha=0.4)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task05_cleveland_and_dumbbell.png"), dpi=150)
    plt.close("all")


# ---------------------------------------------------------------------------
# TASK 6: HEATMAP (RAW, ROW-NORMALISED & STAFFING)
# ---------------------------------------------------------------------------
def run_task6():
    print("=== TASK 6 CALCULATIONS ===")
    day_tot = table5.sum(axis=1)
    slot_tot = table5.sum(axis=0)
    grand = table5.values.sum()
    print("Day totals:\n", day_tot.to_string())
    print("Slot totals:\n", slot_tot.to_string())
    print(f"Grand total: {grand} | Busiest day: {day_tot.idxmax()} ({day_tot.max()}) | Busiest slot: {slot_tot.idxmax()} ({slot_tot.max()})")
    vmin, vmax = table5.values.min(), table5.values.max()
    print(f"Raw min={vmin}, max={vmax}")
    for d, s in [("Mon", "10-12"), ("Wed", "14-16"), ("Fri", "16-18"), ("Sat", "18-20")]:
        v = table5.loc[d, s]
        t = (v - vmin) / (vmax - vmin)
        print(f"  t({d} {s}, v={v}): {t:.3f}")

    row_pct = table5.div(day_tot, axis=0) * 100
    print(f"10-12 share -> Sat: {row_pct.loc['Sat', '10-12']:.2f}% vs Mon: {row_pct.loc['Mon', '10-12']:.2f}%")
    counters = np.ceil(table5 / 30.0).astype(int)
    print("Registration counters needed (30 patients / 2-hr slot):\n", counters)
    print()

    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
    sns.heatmap(table5, annot=True, fmt="d", cmap="viridis", ax=axes[0])
    axes[0].set_title("Raw Patient Arrivals (Day x Slot)")
    sns.heatmap(row_pct, annot=True, fmt=".1f", cmap="viridis", ax=axes[1])
    axes[1].set_title("Row-Normalised Arrivals (% of Day)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task06_arrivals_heatmaps.png"), dpi=150)
    plt.close("all")


# ---------------------------------------------------------------------------
# TASK 7: SINGLE DISTRIBUTION (HISTOGRAMS & KDE)
# ---------------------------------------------------------------------------
def run_task7():
    print("=== TASK 7 CALCULATIONS ===")
    x = table6
    n = len(x)
    mean_v = np.mean(x)
    sd_v = np.std(x, ddof=1)
    q1, med, q3 = np.percentile(x, [25, 50, 75], method="linear")
    iqr = q3 - q1
    sk = skew(x)
    print(f"n={n}: mean={mean_v:.2f}, median={med:.2f}, sd(n-1)={sd_v:.2f}, Q1={q1:.2f}, Q3={q3:.2f}, IQR={iqr:.2f}, skew={sk:.3f}")

    bins10 = np.arange(0, 140, 10)
    bins20 = np.arange(0, 160, 20)
    c10, _ = np.histogram(x, bins=bins10)
    c20, _ = np.histogram(x, bins=bins20)
    print("Width-10 bin counts (0-10..120-130):", c10.tolist())
    print("Width-20 bin counts (0-20..120-140):", c20.tolist())

    k_sturges = 1 + math.log2(n)
    w_fd = 2 * iqr * (n ** (-1.0 / 3.0))
    h_silv = 0.9 * min(sd_v, iqr / 1.34) * (n ** (-1.0 / 5.0))
    print(f"Sturges k = {k_sturges:.2f} | Freedman-Diaconis width = {w_fd:.2f} min | Silverman h = {h_silv:.2f} min")

    def kde_at(val):
        return (1.0 / (n * h_silv * math.sqrt(2 * math.pi))) * np.sum(np.exp(-0.5 * ((val - x) / h_silv) ** 2))

    print(f"KDE density at 40 min: {kde_at(40.0):.5f} | at 100 min: {kde_at(100.0):.5f}\n")

    fig, axes = plt.subplots(1, 3, figsize=(14, 4.5))
    sns.histplot(x, bins=bins10, edgecolor="black", ax=axes[0], color="#4C78A8")
    axes[0].set_title("Histogram (Bin Width = 10 min)")
    axes[0].set_xlabel("Waiting Time (min)")

    sns.histplot(x, bins=bins20, edgecolor="black", ax=axes[1], color="#F58518")
    axes[1].set_title("Histogram (Bin Width = 20 min)")
    axes[1].set_xlabel("Waiting Time (min)")

    sns.kdeplot(x, bw_adjust=1.0, fill=True, ax=axes[2], color="#009E73")
    axes[2].axvline(0, color="red", linestyle="--", label="0 min boundary")
    axes[2].set_title("Gaussian KDE (Silverman)")
    axes[2].set_xlabel("Waiting Time (min)")
    axes[2].legend()

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task07_genmed_hist_kde.png"), dpi=150)
    plt.close("all")


# ---------------------------------------------------------------------------
# TASK 8: MULTIPLE DISTRIBUTIONS SIMULTANEOUSLY
# ---------------------------------------------------------------------------
def run_task8():
    print("=== TASK 8 CALCULATIONS ===")
    bins = np.arange(0, 90, 10)
    df_long = pd.DataFrame([
        {"Department": d, "Wait": v} for d, vals in table7.items() for v in vals
    ])
    for d, vals in table7.items():
        c, _ = np.histogram(vals, bins=bins)
        print(f"{d:13s} -> mean={np.mean(vals):.2f}, sd={np.std(vals, ddof=1):.2f}, bins(0-10..70-80)={c.tolist()}")
    print()

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    sns.histplot(data=df_long, x="Wait", hue="Department", bins=bins, alpha=0.4, element="bars", ax=axes[0, 0])
    axes[0, 0].set_title("(a) Overlapping Histograms")

    sns.kdeplot(data=df_long, x="Wait", hue="Department", fill=True, alpha=0.3, ax=axes[0, 1])
    axes[0, 1].set_title("(b) Overlapping Density Plots")

    sns.histplot(data=df_long, x="Wait", hue="Department", bins=bins, multiple="stack", ax=axes[1, 0])
    axes[1, 0].set_title("(c) Stacked Histogram")

    # Small multiples inside axes[1, 1] via inset/grouped text or separate clean subplot? Let's plot 3-panel FacetGrid-style or clean vertical offset KDE/hist
    for idx, (d, vals) in enumerate(table7.items()):
        axes[1, 1].hist(vals, bins=bins, alpha=0.65, bottom=idx * 6, edgecolor="black", label=d)
    axes[1, 1].set_yticks([2, 8, 14])
    axes[1, 1].set_yticklabels(list(table7.keys()))
    axes[1, 1].set_title("(d) Small-Multiples Comparison (Shared X)")
    axes[1, 1].set_xlabel("Waiting Time (min)")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task08_multi_dist_views.png"), dpi=150)
    plt.close("all")


# ---------------------------------------------------------------------------
# TASK 9: BOXPLOTS (5-NUMBER SUMMARY, FENCES, OUTLIERS)
# ---------------------------------------------------------------------------
def run_task9():
    print("=== TASK 9 CALCULATIONS ===")
    all_groups = dict(table7)
    all_groups["GenMed_T6"] = table6.tolist()
    for name, vals in all_groups.items():
        arr = np.array(vals)
        q1, med, q3 = np.percentile(arr, [25, 50, 75], method="linear")
        iqr = q3 - q1
        lf, uf = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        outliers = arr[(arr < lf) | (arr > uf)].tolist()
        print(f"{name:13s}: min={arr.min()}, Q1={q1:.2f}, med={med:.2f}, Q3={q3:.2f}, max={arr.max()}, IQR={iqr:.2f}, fences=[{lf:.2f}, {uf:.2f}], outliers={outliers}")
    print()

    df_t7 = pd.DataFrame([{"Department": d, "Wait": v} for d, vals in table7.items() for v in vals])
    order = df_t7.groupby("Department")["Wait"].median().sort_values().index
    plt.figure(figsize=(8.5, 5))
    sns.boxplot(data=df_t7, x="Department", y="Wait", order=order, hue="Department", palette="Set2", legend=False)
    sns.stripplot(data=df_t7, x="Department", y="Wait", order=order, color="black", jitter=True, alpha=0.8)
    plt.title("Task 9: Waiting Time Boxplots (Sorted by Median) with Points")
    plt.ylabel("Waiting Time (min)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task09_dept_boxplots_points.png"), dpi=150)
    plt.close("all")


# ---------------------------------------------------------------------------
# TASK 10: VIOLIN & RIDGELINE PLOTS
# ---------------------------------------------------------------------------
def run_task10():
    print("=== TASK 10 CALCULATIONS ===")
    for m, vals in table8.items():
        arr = np.array(vals)
        q1, med, q3 = np.percentile(arr, [25, 50, 75], method="linear")
        gt45 = int(np.sum(arr > 45))
        print(f"{m:8s}: median={med:.1f}, Q1={q1:.2f}, Q3={q3:.2f}, mean={arr.mean():.1f}, >45 min={gt45}")
    jan_med = np.median(table8["January"])
    jul_med = np.median(table8["July"])
    print(f"Jan->Jul median change: +{jul_med - jan_med:.1f} min (+{(jul_med - jan_med)/jan_med*100:.1f}%)\n")

    df_t7 = pd.DataFrame([{"Department": d, "Wait": v} for d, vals in table7.items() for v in vals])
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    sns.violinplot(data=df_t7, x="Department", y="Wait", inner="quartile", cut=0, hue="Department", palette="Set2", legend=False, ax=ax)
    ax.set_title("Task 10a: Violin Plots (inner='quartile', cut=0)")
    ax.set_ylabel("Waiting Time (min)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task10_violin_cut0.png"), dpi=150)
    plt.close("all")

    df_t8 = pd.DataFrame({m: vals for m, vals in table8.items()})
    fig, axes = joypy.joyplot(df_t8, overlap=1.2, colormap=plt.cm.viridis, figsize=(8, 5),
                              title="Task 10b: Ridgeline Plot of General Medicine Waiting Times")
    plt.xlabel("Waiting Time (min)")
    plt.savefig(os.path.join(OUT_DIR, "task10_ridgeline.png"), dpi=150, bbox_inches="tight")
    plt.close("all")


# ---------------------------------------------------------------------------
# TASK 11: INTEGRATE, REVISE & DEFEND (40 DEPTS, 365x24 HEATMAP)
# ---------------------------------------------------------------------------
def run_task11():
    print("=== TASK 11 CALCULATIONS ===")
    print(f"Heatmap cells (365 x 24): {365 * 24}")
    print(f"Average waiting times per department (250,000 / 40): {250000 / 40:.0f}")
    print(f"Height per department in 15 cm dot plot (40 depts): {150.0 / 40.0:.2f} mm\n")

    rng = np.random.default_rng(7)
    depts = [f"Dept_{i:02d}" for i in range(1, 41)]
    visits = np.sort(rng.integers(400, 5200, 40))
    cols = ["#D55E00" if i >= 30 else "#888888" for i in range(40)]
    fig, ax = plt.subplots(figsize=(6.5, 6.2))
    ax.hlines(depts, 0, visits, color="#CCCCCC", linewidth=0.9)
    ax.scatter(visits, depts, c=cols, s=22, zorder=3)
    ax.set_title("Task 11: 40-Department Sorted Dot Plot (Top 10 Highlighted)")
    ax.set_xlabel("OPD Visits")
    ax.tick_params(axis="y", labelsize=6)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "task11_redesigned_40_depts.png"), dpi=150)
    plt.close("all")


if __name__ == "__main__":
    run_task2()
    run_task3()
    run_task4()
    run_task5()
    run_task6()
    run_task7()
    run_task8()
    run_task9()
    run_task10()
    run_task11()
    print("All Assignment 2 charts saved to:", OUT_DIR)
