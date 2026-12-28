# SET 10 - EXPERIMENT 3
# Aim: Plot Balls_Faced against Runs with marker size showing Sixes, label every
#      point with ax.annotate(), and highlight Strike_Rate > 145 in a contrasting colour.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Player_ID": ["P01","P02","P03","P04","P05","P06"],
    "Runs": [520,410,610,260,380,210],
    "Balls_Faced": [380,290,420,160,300,140],
    "Sixes": [22,25,30,21,14,16],
    "Strike_Rate": [136.8,141.4,145.2,162.5,126.7,150.0]
})

high_sr = df[df["Strike_Rate"] > 145]
other = df[df["Strike_Rate"] <= 145]

fig, ax = plt.subplots(figsize=(9, 5))
ax.scatter(other["Balls_Faced"], other["Runs"], s=other["Sixes"] * 15,
           color="#4C78A8", alpha=0.8, edgecolor="black", label="Strike Rate <= 145")
ax.scatter(high_sr["Balls_Faced"], high_sr["Runs"], s=high_sr["Sixes"] * 15,
           color="#E45756", alpha=0.85, edgecolor="black", label="Strike Rate > 145")

for _, row in df.iterrows():
    ax.annotate(
        f"{row['Player_ID']} (SR:{row['Strike_Rate']})",
        (row["Balls_Faced"], row["Runs"]),
        xytext=(8, 4),
        textcoords="offset points",
        fontsize=9
    )

ax.set_xlim(110, 485)
ax.set_title("Balls Faced vs Runs (Marker Size = Sixes, Highlight SR > 145)")
ax.set_xlabel("Balls Faced")
ax.set_ylabel("Runs")
ax.legend(loc="upper left")
ax.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()

print(df[["Player_ID", "Balls_Faced", "Runs", "Sixes", "Strike_Rate"]].to_string(index=False))
