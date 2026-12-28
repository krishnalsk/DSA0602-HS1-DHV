# SET 12 - EXPERIMENT 2
# Aim: Draw a radar chart on Matplotlib polar axes comparing Energy, Danceability,
#      and Valence profiles of Pop, Rock, and Classical tracks.
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Genre": ["Pop","Hip-Hop","Rock","Classical","EDM","Indie"],
    "Energy": [0.72,0.68,0.88,0.20,0.92,0.45],
    "Danceability": [0.80,0.85,0.52,0.25,0.75,0.60],
    "Valence": [0.65,0.48,0.40,0.30,0.58,0.70]
})

subset = df[df["Genre"].isin(["Pop", "Rock", "Classical"])].set_index("Genre")
metrics = ["Energy", "Danceability", "Valence"]
angles = np.linspace(0, 2 * np.pi, len(metrics), endpoint=False).tolist()
angles += angles[:1]

fig, ax = plt.subplots(figsize=(7, 6), subplot_kw={"projection": "polar"})
colors = {"Pop": "#4C78A8", "Rock": "#E45756", "Classical": "#54A24B"}

for genre, row in subset.iterrows():
    vals = row[metrics].tolist()
    vals += vals[:1]
    ax.plot(angles, vals, linewidth=2, label=genre, color=colors[genre])
    ax.fill(angles, vals, alpha=0.18, color=colors[genre])

ax.set_xticks(angles[:-1])
ax.set_xticklabels(metrics, fontsize=10)
ax.set_ylim(0, 1.0)
ax.set_title("Audio Feature Profiles: Pop vs Rock vs Classical", y=1.08)
ax.legend(loc="upper right", bbox_to_anchor=(1.22, 1.1))
plt.tight_layout()
plt.show()

print(subset[metrics])
