# SET 10 - EXPERIMENT 2
# Aim: Calculate the share of runs scored in boundaries ((4*Fours + 6*Sixes)/Runs)
#      for player P03 and display it as a 10x10 waffle chart using pywaffle.
import matplotlib.pyplot as plt
from pywaffle import Waffle

runs = 610
fours = 55
sixes = 30
boundary_runs = 4 * fours + 6 * sixes
non_boundary_runs = runs - boundary_runs

boundary_pct = round((boundary_runs / runs) * 100)
non_boundary_pct = 100 - boundary_pct
print(f"P03 Boundary Runs: {boundary_runs}/{runs} ({(boundary_runs / runs) * 100:.2f}%)")

fig = plt.figure(
    FigureClass=Waffle,
    rows=10,
    columns=10,
    values={
        f"Boundary Runs ({boundary_pct}%)": boundary_pct,
        f"Non-Boundary Runs ({non_boundary_pct}%)": non_boundary_pct
    },
    colors=["#E45756", "#D3D3D3"],
    title={"label": "P03 Boundary vs Non-Boundary Run Share (10x10 Waffle)", "loc": "center"},
    legend={"loc": "lower center", "bbox_to_anchor": (0.5, -0.15), "ncol": 2},
    figsize=(7, 6)
)
plt.tight_layout()
plt.show()
