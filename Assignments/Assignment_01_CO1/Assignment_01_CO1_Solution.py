"""
DSA06 - Assignment 1 (CO1): Aesthetics, Axes and Colour
Redesigning the Monthly Market Bulletin of a State Agricultural Marketing Board
Complete Python solution for Tasks 2 through 11 (calculations + charts).
"""

import os
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.colors as mcolors
from colorspacious import cspace_convert

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUT_DIR, exist_ok=True)


# ---------------------------------------------------------------------------
# HELPER FUNCTIONS (COLOUR SCIENCE & SCALES)
# ---------------------------------------------------------------------------
def hex_to_rgb255(hex_str: str):
    h = hex_str.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def relative_luminance(hex_str: str) -> float:
    r, g, b = [c / 255.0 for c in hex_to_rgb255(hex_str)]
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(hex1: str, hex2: str) -> float:
    l1 = relative_luminance(hex1)
    l2 = relative_luminance(hex2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def grayscale_y(hex_str: str) -> float:
    r, g, b = hex_to_rgb255(hex_str)
    return 0.299 * r + 0.587 * g + 0.114 * b


# ---------------------------------------------------------------------------
# DATASETS (TABLES 3 TO 11)
# ---------------------------------------------------------------------------
table3 = pd.DataFrame({
    "Market": ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10"],
    "Crop_group": ["Vegetables", "Fruits", "Cereals", "Pulses", "Spices",
                   "Flowers", "Vegetables", "Spices", "Fruits", "Cereals"],
    "Arrivals_t": [52000, 18500, 7400, 2600, 950, 410, 120, 45, 3200, 0],
    "Modal_price": [1850, 3400, 2300, 6800, 12500, 9600, 2100, 15800, 4100, 2250],
    "Grade": ["B", "A", "A", "B", "A", "C", "C", "B", "B", "C"]
})

table4 = pd.DataFrame({
    "Market": ["K1", "K2", "K3", "K4", "K5", "K6", "K7", "K8"],
    "Price_2024": [22, 35, 18, 41, 27, 15, 30, 24],
    "Price_2025": [28, 31, 26, 44, 25, 21, 39, 24]
})

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
table5_onion = pd.DataFrame({
    "Month": months,
    "Price_Rs_kg": [34, 30, 26, 22, 21, 24, 29, 38, 52, 68, 61, 45]
})

table6_rain = pd.DataFrame({
    "Month": months,
    "Rainfall_mm": [25, 10, 15, 40, 60, 50, 70, 110, 120, 280, 350, 140]
})

table7_wind = pd.DataFrame({
    "Direction": ["N", "NE", "E", "SE", "S", "SW", "W", "NW"],
    "Days_pct": [8, 22, 18, 9, 6, 12, 15, 10]
})

table8_pal = pd.DataFrame({
    "Crop_group": ["Vegetables", "Fruits", "Pulses", "Cereals", "Spices", "Flowers"],
    "Normal_hex": ["#E41A1C", "#4DAF4A", "#377EB8", "#FF7F00", "#984EA3", "#FFFF33"],
    "Deut_hex": ["#938208", "#A69852", "#5274B7", "#C4AE00", "#586EA1", "#FFFA47"]
})

table9_dist = pd.DataFrame({
    "District": ["Chennai", "Coimbatore", "Madurai", "Salem", "Tiruchirappalli",
                 "Tirunelveli", "Vellore", "Erode", "Thanjavur", "Dindigul"],
    "Change_pct": [12.4, -6.8, 3.1, -18.0, 7.5, -2.2, 25.0, -11.6, 0.4, 16.9]
})

table10_pal = {
    "P1 (viridis)": ["#440154", "#3B528B", "#21908C", "#5DC863", "#FDE725"],
    "P2 (rainbow)": ["#FF0000", "#FFFF00", "#00FF00", "#00FFFF", "#0000FF"],
    "P3 (Blues)":   ["#EFF3FF", "#BDD7E7", "#6BAED6", "#3182BD", "#08519C"]
}

# Okabe-Ito colorblind-safe qualitative palette for 6 crop groups
OKABE_ITO = {
    "Vegetables": "#0072B2",  # Blue
    "Fruits":     "#009E73",  # Bluish green
    "Pulses":     "#CC79A7",  # Reddish purple
    "Cereals":    "#E69F00",  # Orange
    "Spices":     "#D55E00",  # Vermilion
    "Flowers":    "#56B4E9",  # Sky blue (replaces pale yellow for >3:1 contrast on white)
}
GRADE_MARKERS = {"A": "o", "B": "s", "C": "^"}


# ---------------------------------------------------------------------------
# TASK 2: FIVE-VARIABLE CHART
# ---------------------------------------------------------------------------
def run_task2():
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for grade, marker in GRADE_MARKERS.items():
        sub = table3[table3["Grade"] == grade]
        ax.scatter(
            sub["Modal_price"],
            np.sqrt(sub["Arrivals_t"]),
            s=np.maximum(sub["Arrivals_t"] / 80, 45),
            c=[OKABE_ITO[cg] for cg in sub["Crop_group"]],
            marker=marker,
            edgecolor="black",
            alpha=0.85,
            label=f"Grade {grade}"
        )
    for _, r in table3.iterrows():
        ax.annotate(f"{r['Market']} ({r['Crop_group'][:3]})",
                    (r["Modal_price"], math.sqrt(r["Arrivals_t"])),
                    xytext=(6, 4), textcoords="offset points", fontsize=8)
    ax.set_title("Task 2: Five-Variable Market Overview (Position, Colour, Shape & Size)")
    ax.set_xlabel("Modal Price (Rs/quintal)")
    ax.set_ylabel("sqrt(Arrivals) [tonnes^0.5]")
    ax.grid(True, linestyle=":", alpha=0.4)
    ax.legend(title="Quality Grade", loc="upper right")
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task02_five_variable_chart.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# TASK 3: SCALES (POSITION, AREA-TRUE RADII, PYTHON BUBBLE CHART)
# ---------------------------------------------------------------------------
def run_task3():
    print("=== TASK 3 CALCULATIONS ===")
    L_cm, vmin, vmax = 15.0, 0.0, 16000.0
    for m in ["M1", "M5", "M8"]:
        p = float(table3.loc[table3["Market"] == m, "Modal_price"].iloc[0])
        pos = L_cm * (p - vmin) / (vmax - vmin)
        print(f"Position of {m} (price={p:.0f}): {pos:.4f} cm")
    price_at_9 = vmin + (9.0 / L_cm) * (vmax - vmin)
    print(f"Price at 9.0 cm: {price_at_9:.1f} Rs/quintal")

    arr_max = 52000.0
    r_max = 1.0
    for m in ["M4", "M5", "M7"]:
        a = float(table3.loc[table3["Market"] == m, "Arrivals_t"].iloc[0])
        r_true = r_max * math.sqrt(a / arr_max)
        r_bad = r_max * (a / arr_max)
        print(f"{m} (arrivals={a:.0f}): area-true r = {r_true:.4f} cm | linear-radius trap r = {r_bad:.5f} cm")
    a_m4 = 2600.0
    ratio_small = (r_max * math.sqrt(a_m4 / arr_max)) ** 2 / ((r_max * (a_m4 / arr_max)) ** 2)
    print(f"M4 area ratio (true / linear-radius): {ratio_small:.1f}x too small if radius ~ arrivals\n")

    fig, ax = plt.subplots(figsize=(9, 5))
    for grade, marker in GRADE_MARKERS.items():
        sub = table3[table3["Grade"] == grade]
        # s is area in points^2; proportional to Arrivals_t (with M1=650 pt^2, M10=20 pt^2 hollow)
        sizes = [max(a / 52000.0 * 650.0, 35.0) for a in sub["Arrivals_t"]]
        ax.scatter(
            sub["Modal_price"],
            [1 if g == "A" else (2 if g == "B" else 3) for g in sub["Grade"]],
            s=sizes,
            c=[OKABE_ITO[cg] for cg in sub["Crop_group"]],
            marker=marker,
            edgecolor="black",
            alpha=0.85
        )
    for _, r in table3.iterrows():
        yval = 1 if r["Grade"] == "A" else (2 if r["Grade"] == "B" else 3)
        dx = -10 if r["Market"] == "M7" else (10 if r["Market"] == "M10" else 0)
        ax.annotate(r["Market"], (r["Modal_price"], yval),
                    xytext=(dx, 10), textcoords="offset points", ha="center", fontsize=8.5)
    ax.set_xlim(0, 16000)
    ax.set_xticks([0, 4000, 8000, 12000, 16000])
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"Rs {int(x):,}"))
    ax.set_yticks([1, 2, 3])
    ax.set_yticklabels(["Grade A", "Grade B", "Grade C"])
    ax.set_ylim(0.4, 3.6)
    ax.set_xlabel("Modal Price (Rs/quintal)")
    ax.set_title("Task 3: Scaled Bubble Plot (15 cm Price Axis, Area-True Arrivals)")
    ax.grid(True, axis="x", linestyle=":", alpha=0.4)
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task03_scaled_bubble_chart.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# TASK 4: CARTESIAN COORDINATES & ASPECT RATIO
# ---------------------------------------------------------------------------
def run_task4():
    print("=== TASK 4 CALCULATIONS ===")
    t4 = table4.copy()
    t4["Pct_change"] = ((t4["Price_2025"] - t4["Price_2024"]) / t4["Price_2024"]) * 100
    above = (t4["Price_2025"] > t4["Price_2024"]).sum()
    on = (t4["Price_2025"] == t4["Price_2024"]).sum()
    below = (t4["Price_2025"] < t4["Price_2024"]).sum()
    print(f"Panel size (10 to 50 at 0.2 cm/Rs): {(50-10)*0.2:.1f} cm x {(50-10)*0.2:.1f} cm")
    print(t4.round(2).to_string(index=False))
    print(f"Counts -> Above (rose): {above}, On (unchanged): {on}, Below (fell): {below}")

    fig, ax = plt.subplots(figsize=(6.5, 6.5))
    ax.scatter(t4["Price_2024"], t4["Price_2025"], s=95, color="#0072B2", edgecolor="black", zorder=3)
    for _, r in t4.iterrows():
        ax.annotate(r["Market"], (r["Price_2024"], r["Price_2025"]),
                    xytext=(5, 4), textcoords="offset points", fontsize=8.5)
    ax.plot([10, 50], [10, 50], "r--", label="No Change (y = x)")
    ax.set_xlim(10, 50)
    ax.set_ylim(10, 50)
    ax.set_aspect("equal")
    ax.set_xlabel("2024 Tomato Price (Rs/kg)")
    ax.set_ylabel("2025 Tomato Price (Rs/kg)")
    ax.set_title("Task 4a: Tomato Price 2025 vs 2024 (Equal Aspect Ratio)")
    ax.legend()
    ax.grid(True, linestyle=":", alpha=0.4)
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task04_tomato_equal_axes.png"), dpi=150)
    plt.close(fig)

    # Onion aspect ratio slopes
    dx_cm = 12.0 / 11.0
    prices = table5_onion["Price_Rs_kg"].values
    diffs = np.diff(prices)
    max_rise_idx = int(np.argmax(diffs))
    max_fall_idx = int(np.argmin(diffs))
    for h_cm in [4.0, 12.0]:
        cm_per_rs = h_cm / (80.0 - 20.0)
        dy_rise = diffs[max_rise_idx] * cm_per_rs
        dy_fall = diffs[max_fall_idx] * cm_per_rs
        ang_rise = math.degrees(math.atan2(dy_rise, dx_cm))
        ang_fall = math.degrees(math.atan2(dy_fall, dx_cm))
        print(f"Onion height {h_cm:.0f} cm -> Steepest rise ({months[max_rise_idx]}->{months[max_rise_idx+1]}, +{diffs[max_rise_idx]} Rs): {ang_rise:.2f} deg | "
              f"Steepest fall ({months[max_fall_idx]}->{months[max_fall_idx+1]}, {diffs[max_fall_idx]} Rs): {ang_fall:.2f} deg")
    print()

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    for ax, h_lbl in zip(axes, ["Low Height (4 cm equiv.)", "Tall Height (12 cm equiv.)"]):
        ax.plot(table5_onion["Month"], table5_onion["Price_Rs_kg"], marker="o", color="#D55E00", linewidth=2)
        ax.set_ylim(20, 80)
        ax.set_title(f"Onion Price 2025 - {h_lbl}")
        ax.set_ylabel("Price (Rs/kg)")
        ax.tick_params(axis="x", rotation=45)
        ax.grid(True, linestyle=":", alpha=0.4)
    axes[1].set_box_aspect(1.0)
    axes[0].set_box_aspect(4.0 / 12.0)
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task04_onion_aspect_ratio.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# TASK 5: NONLINEAR AXES (LOG & SQRT)
# ---------------------------------------------------------------------------
def run_task5():
    print("=== TASK 5 CALCULATIONS ===")
    rows = []
    for _, r in table3.iterrows():
        a = r["Arrivals_t"]
        pos_lin = 12.0 * (a / 52000.0)
        pos_sqrt = 12.0 * math.sqrt(a / 52000.0)
        if a > 0:
            l10 = math.log10(a)
            pos_log = 3.0 * (l10 - 1.0)  # 10 to 100,000 => 4 decades * 3 cm
        else:
            l10, pos_log = None, None
        rows.append((r["Market"], a, l10, pos_log, pos_lin, pos_sqrt))
    res = pd.DataFrame(rows, columns=["Market", "Arrivals", "log10", "Log_cm", "Linear_cm", "Sqrt_cm"])
    print(res.round(3).to_string(index=False))
    crowd_lin = (res["Linear_cm"] <= 1.0).sum()
    crowd_sqrt = (res["Sqrt_cm"] <= 1.0).sum()
    print(f"Markets in first 1 cm -> Linear: {crowd_lin}, Sqrt: {crowd_sqrt}")
    print(f"Equal ratio check: 120 -> {3*(math.log10(120)-1):.3f} cm, 1200 -> {3*(math.log10(1200)-1):.3f} cm, 12000 -> {3*(math.log10(12000)-1):.3f} cm (all +3.000 cm per x10)\n")

    nz = table3[table3["Arrivals_t"] > 0].sort_values("Arrivals_t")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(nz["Arrivals_t"], nz["Market"], s=90, color="#0072B2", edgecolor="black", zorder=3)
    ax.set_xscale("log")
    ax.set_xlim(10, 100000)
    ax.xaxis.set_major_locator(mticker.LogLocator(base=10.0, numticks=6))
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    ax.set_xlabel("Arrivals (tonnes, log10 scale; M10 = 0 t noted separately)")
    ax.set_title("Task 5: Non-Zero Market Arrivals on Log10 Axis")
    ax.grid(True, which="both", linestyle=":", alpha=0.4)
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task05_arrivals_log_axis.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# TASK 6: POLAR COORDINATES (RAINFALL & WIND ROSE)
# ---------------------------------------------------------------------------
def run_task6():
    print("=== TASK 6 CALCULATIONS ===")
    r_oct = 6.0 * (280.0 / 350.0)
    theta_oct_deg = (10 - 0.5) * 30.0
    theta_oct_rad = math.radians(theta_oct_deg)
    x_oct = r_oct * math.sin(theta_oct_rad)
    y_oct = r_oct * math.cos(theta_oct_rad)
    print(f"October bar: r = {r_oct:.2f} cm, angle = {theta_oct_deg:.1f} deg CW from N, (x, y) = ({x_oct:.3f}, {y_oct:.3f}) cm")
    rain_ratio = 350.0 / 110.0
    area_ratio = rain_ratio ** 2
    print(f"Nov/Aug rainfall ratio: {rain_ratio:.3f} | Wedge area ratio (linear r): {area_ratio:.2f}\n")
    share_nne_e = table7_wind.loc[table7_wind["Direction"].isin(["N", "NE", "E"]), "Days_pct"].sum()
    print(f"Prevailing wind: NE (22%) | Share from N, NE, E: {share_nne_e}%\n")

    fig = plt.figure(figsize=(12, 5.5))
    ax1 = fig.add_subplot(1, 2, 1, projection="polar")
    ax1.set_theta_zero_location("N")
    ax1.set_theta_direction(-1)
    angles_m = np.deg2rad((np.arange(1, 13) - 0.5) * 30.0)
    # Area-true radius: sqrt(Rainfall / 350)
    radii_m = np.sqrt(table6_rain["Rainfall_mm"])
    ax1.bar(angles_m, radii_m, width=np.deg2rad(26), color="#0072B2", alpha=0.8)
    ax1.set_xticks(angles_m)
    ax1.set_xticklabels(months)
    ax1.set_title("Task 6a: Monthly Rainfall (Sqrt-Radius Polar)")

    ax2 = fig.add_subplot(1, 2, 2, projection="polar")
    ax2.set_theta_zero_location("N")
    ax2.set_theta_direction(-1)
    angles_w = np.deg2rad(np.arange(8) * 45.0)
    ax2.bar(angles_w, table7_wind["Days_pct"], width=np.deg2rad(38), color="#009E73", alpha=0.8)
    ax2.set_xticks(angles_w)
    ax2.set_xticklabels(table7_wind["Direction"])
    ax2.set_title("Task 6b: Wind Rose (% Days)")
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task06_rainfall_polar_windrose.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# TASK 7: COLOUR TO DISTINGUISH
# ---------------------------------------------------------------------------
def run_task7():
    print("=== TASK 7 CALCULATIONS ===")
    t8 = table8_pal.copy()
    t8["L_normal"] = t8["Normal_hex"].apply(relative_luminance)
    t8["CR_white"] = t8["Normal_hex"].apply(lambda h: contrast_ratio(h, "#FFFFFF"))
    t8["Below_3_1"] = t8["CR_white"] < 3.0
    print(t8[["Crop_group", "Normal_hex", "L_normal", "CR_white", "Below_3_1"]].round(3).to_string(index=False))

    deut_map = dict(zip(t8["Crop_group"], t8["Deut_hex"]))
    cr_vf = contrast_ratio(deut_map["Vegetables"], deut_map["Fruits"])
    cr_vc = contrast_ratio(deut_map["Vegetables"], deut_map["Cereals"])
    print(f"Deuteranopia contrast -> Veg vs Fruits: {cr_vf:.2f}:1 | Veg vs Cereals: {cr_vc:.2f}:1")

    for cg in ["Cereals", "Flowers"]:
        print(f"Revised Okabe-Ito {cg} ({OKABE_ITO[cg]}) CR vs white: {contrast_ratio(OKABE_ITO[cg], '#FFFFFF'):.2f}:1")
    print()

    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    for i, (_, r) in enumerate(table3.iterrows()):
        ax.scatter(r["Modal_price"], i, color=OKABE_ITO[r["Crop_group"]],
                   marker=GRADE_MARKERS[r["Grade"]], s=130, edgecolor="black")
        ax.text(r["Modal_price"] + 300, i, f"{r['Market']} - {r['Crop_group']} (Grade {r['Grade']})",
                va="center", fontsize=8.5)
    ax.set_xlim(0, 21500)
    ax.set_yticks([])
    ax.set_xlabel("Modal Price (Rs/quintal)")
    ax.set_title("Task 7: Revised Okabe-Ito Palette + Redundant Grade Shape")
    ax.grid(axis="x", linestyle=":", alpha=0.4)
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task07_qualitative_palette_revised.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# TASK 8: COLOUR TO REPRESENT DATA VALUES (DIVERGING & SEQUENTIAL)
# ---------------------------------------------------------------------------
def run_task8():
    print("=== TASK 8 CALCULATIONS ===")
    t9 = table9_dist.copy().sort_values("Change_pct")
    t9["Norm_t"] = (t9["Change_pct"] + 25.0) / 50.0
    print(t9.round(3).to_string(index=False))
    bins = [-25, -15, -5, 5, 15, 25]
    counts = pd.cut(t9["Change_pct"], bins=bins, include_lowest=True).value_counts().sort_index()
    print("\n5-Class Counts:\n", counts)
    print()

    fig, ax = plt.subplots(figsize=(9, 5))
    norm = mcolors.TwoSlopeNorm(vmin=-25, vcenter=0, vmax=25)
    cmap = plt.get_cmap("RdBu_r")
    colors = [cmap(norm(v)) for v in t9["Change_pct"]]
    bars = ax.barh(t9["District"], t9["Change_pct"], color=colors, edgecolor="black")
    ax.axvline(0, color="black", linewidth=1)
    for bar, v in zip(bars, t9["Change_pct"]):
        ax.text(v + (0.6 if v >= 0 else -0.6), bar.get_y() + bar.get_height() / 2,
                f"{v:+.1f}%", va="center", ha="left" if v >= 0 else "right", fontsize=8.5)
    ax.set_xlim(-23, 30)
    ax.set_xlabel("Modal Price Change 2024->2025 (%)")
    ax.set_title("Task 8: District Price Change (RdBu_r, TwoSlopeNorm vcenter=0)")
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task08_price_change_diverging.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# TASK 9: COLOUR TO HIGHLIGHT
# ---------------------------------------------------------------------------
def run_task9():
    print("=== TASK 9 CALCULATIONS ===")
    hi, ctx, txt, bg = "#D55E00", "#BBBBBB", "#333333", "#FFFFFF"
    hi_safe = "#9E3B00"
    print(f"CR(highlight {hi} vs white): {contrast_ratio(hi, bg):.2f}:1")
    print(f"CR(context {ctx} vs white): {contrast_ratio(ctx, bg):.2f}:1")
    print(f"CR(text {txt} vs white): {contrast_ratio(txt, bg):.2f}:1")
    print(f"CR(highlight {hi} vs context {ctx}): {contrast_ratio(hi, ctx):.2f}:1")
    print(f"Grayscale Y -> highlight {hi}: {grayscale_y(hi):.1f}, context {ctx}: {grayscale_y(ctx):.1f}, "
          f"print-safe {hi_safe}: {grayscale_y(hi_safe):.1f} (CR vs white: {contrast_ratio(hi_safe, bg):.2f}:1)\n")

    t3s = table3.sort_values("Modal_price")
    fig, ax = plt.subplots(figsize=(9, 5))
    cols = [hi_safe if m == "M5" else ctx for m in t3s["Market"]]
    bars = ax.barh(t3s["Market"], t3s["Modal_price"], color=cols)
    ax.bar_label(bars, fmt="Rs %d", padding=4, fontsize=8.5, color=txt)
    ax.set_xlim(0, 18500)
    ax.set_xlabel("Modal Price (Rs/quintal)")
    ax.set_title("Task 9: Highlighting Market M5 (Print-Safe Accent #9E3B00)")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task09_highlight_market_m5.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# TASK 10: PALETTE EVALUATION & DEUTERANOMALY SIMULATION
# ---------------------------------------------------------------------------
def run_task10():
    print("=== TASK 10 CALCULATIONS ===")
    for name, hexes in table10_pal.items():
        Ls = [round(relative_luminance(h), 3) for h in hexes]
        Ys = [round(grayscale_y(h), 1) for h in hexes]
        mono_L = all(Ls[i] <= Ls[i+1] for i in range(4)) or all(Ls[i] >= Ls[i+1] for i in range(4))
        mono_Y = all(Ys[i] <= Ys[i+1] for i in range(4)) or all(Ys[i] >= Ys[i+1] for i in range(4))
        print(f"{name}: L={Ls} (mono={mono_L}) | Y={Ys} (mono={mono_Y})")
    print()

    # Simulate P1 (viridis) under deuteranomaly (severity=100) using colorspacious
    p1 = table10_pal["P1 (viridis)"]
    rgb_norm = np.array([[c / 255.0 for c in hex_to_rgb255(h)] for h in p1])
    deut_rgb = np.clip(cspace_convert(rgb_norm, {"name": "sRGB1+CVD", "cvd_type": "deuteranomaly", "severity": 100}, "sRGB1"), 0, 1)

    fig, axes = plt.subplots(2, 1, figsize=(8, 3.6))
    for i, c in enumerate(rgb_norm):
        axes[0].bar(i, 1, color=c, width=0.9)
        axes[0].text(i, 0.5, p1[i], ha="center", va="center", color="white" if i < 3 else "black", fontsize=8.5)
    axes[0].set_title("P1 (viridis) - Normal Vision")
    axes[0].axis("off")

    for i, c in enumerate(deut_rgb):
        axes[1].bar(i, 1, color=c, width=0.9)
        axes[1].text(i, 0.5, f"Step {i+1}", ha="center", va="center", color="white" if i < 3 else "black", fontsize=8.5)
    axes[1].set_title("P1 (viridis) - Simulated Deuteranomaly (colorspacious)")
    axes[1].axis("off")
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "task10_palette_deuteranomaly_sim.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# TASK 11: REUSABLE STYLE + REDESIGNED 30-DISTRICT MOBILE/PRINT COMPONENT
# ---------------------------------------------------------------------------
BULLETIN_STYLE = {
    "font.size": 8.5,
    "axes.titlesize": 10,
    "axes.labelsize": 8.5,
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
}

def get_bulletin_palette(kind: str):
    if kind == "qualitative":
        return list(OKABE_ITO.values())
    if kind == "sequential":
        return "viridis"
    if kind == "diverging":
        return "RdBu_r"
    return ["#9E3B00", "#BBBBBB"]


def run_task11():
    print("=== TASK 11 CALCULATIONS ===")
    bar_height_per_dist_mm = (12.0 * 10.0) / 30.0
    print(f"Height per district in 12 cm tall bar chart (30 districts): {bar_height_per_dist_mm:.1f} mm")

    # Demonstrate redesigned 30-district sorted dot plot for 9 cm mobile width & B&W print
    rng = np.random.default_rng(42)
    dists = [f"Dist_{i:02d}" for i in range(1, 31)]
    vals = np.round(rng.uniform(-20, 25, 30), 1)
    df30 = pd.DataFrame({"District": dists, "Change_pct": vals}).sort_values("Change_pct")

    with plt.rc_context(BULLETIN_STYLE):
        fig, ax = plt.subplots(figsize=(3.54, 5.2))  # 3.54 in = 9 cm mobile width
        cols = ["#9E3B00" if abs(v) >= 15 else "#666666" for v in df30["Change_pct"]]
        ax.hlines(df30["District"], 0, df30["Change_pct"], color="#BBBBBB", linewidth=1)
        ax.scatter(df30["Change_pct"], df30["District"], c=cols, s=25, zorder=3)
        ax.axvline(0, color="#333333", linewidth=0.9)
        ax.set_xlabel("Price Change (%)")
        ax.set_title("30-District Price Change\n(9 cm Mobile / B&W Safe)", fontsize=9)
        ax.tick_params(axis="y", labelsize=6.5)
        plt.tight_layout()
        fig.savefig(os.path.join(OUT_DIR, "task11_redesigned_30_districts.png"), dpi=150)
        plt.close(fig)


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
    print("All 10 chart PNGs saved to:", OUT_DIR)
