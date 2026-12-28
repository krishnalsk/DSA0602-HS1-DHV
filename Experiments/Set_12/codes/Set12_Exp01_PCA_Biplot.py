# SET 12 - EXPERIMENT 1
# Aim: Scale Tempo_BPM, Energy, Danceability, Valence, Duration_sec with StandardScaler,
#      perform PCA with scikit-learn, and draw a PCA biplot (scores + loading arrows).
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

df = pd.DataFrame({
    "Track_ID": ["S01","S02","S03","S04","S05","S06"],
    "Genre": ["Pop","Hip-Hop","Rock","Classical","EDM","Indie"],
    "Tempo_BPM": [118,92,140,70,128,105],
    "Energy": [0.72,0.68,0.88,0.20,0.92,0.45],
    "Danceability": [0.80,0.85,0.52,0.25,0.75,0.60],
    "Valence": [0.65,0.48,0.40,0.30,0.58,0.70],
    "Duration_sec": [205,180,245,320,210,230]
})

features = ["Tempo_BPM", "Energy", "Danceability", "Valence", "Duration_sec"]
X_scaled = StandardScaler().fit_transform(df[features])

pca = PCA(n_components=2)
scores = pca.fit_transform(X_scaled)
loadings = pca.components_.T

print("Explained Variance Ratio:", pca.explained_variance_ratio_.round(4))
load_df = pd.DataFrame(loadings, index=features, columns=["PC1", "PC2"])
print("\nPCA Loadings:\n", load_df.round(3))

fig, ax = plt.subplots(figsize=(8.5, 6.5))
ax.scatter(scores[:, 0], scores[:, 1], s=110, color="#4C78A8", edgecolor="black", zorder=3)
for i, row in df.iterrows():
    ax.annotate(f"{row['Track_ID']} ({row['Genre']})", (scores[i, 0], scores[i, 1]),
                xytext=(6, 4), textcoords="offset points", fontsize=9)

scale = 2.5
for j, feat in enumerate(features):
    lx, ly = loadings[j, 0] * scale, loadings[j, 1] * scale
    ax.arrow(0, 0, lx, ly, color="#E45756", width=0.02, head_width=0.08, length_includes_head=True)
    ax.text(lx * 1.12, ly * 1.12, feat, color="#E45756", fontsize=9, fontweight="bold", ha="center")

ax.axhline(0, color="gray", linestyle="--", linewidth=0.8)
ax.axvline(0, color="gray", linestyle="--", linewidth=0.8)
ax.set_xlabel(f"PC1 ({pca.explained_variance_ratio_[0]*100:.1f}%)")
ax.set_ylabel(f"PC2 ({pca.explained_variance_ratio_[1]*100:.1f}%)")
ax.set_title("PCA Biplot of Music Streaming Audio Features")
ax.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()
