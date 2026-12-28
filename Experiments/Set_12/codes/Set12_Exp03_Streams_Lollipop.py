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
