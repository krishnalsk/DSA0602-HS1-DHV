# SET 15 - EXPERIMENT 1
# Aim: Calculate engagement rate = (Likes + Comments + Shares) / (Followers_K * 1000) * 100
#      for each post and draw a dot plot sorted by engagement rate.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Post_ID": ["P01","P02","P03","P04","P05","P06"],
    "Platform": ["Instagram","YouTube","Instagram","X","YouTube","LinkedIn"],
    "Content_Type": ["Reel","Video","Carousel","Thread","Short","Article"],
    "Followers_K": [250,820,250,120,820,60],
    "Likes": [18500,42000,9200,3100,26500,2400],
    "Comments": [640,2100,310,420,980,180],
    "Shares": [1200,3500,450,900,2200,260]
})
df["Engagement_Rate_pct"] = (df["Likes"] + df["Comments"] + df["Shares"]) / (df["Followers_K"] * 1000) * 100
df = df.sort_values("Engagement_Rate_pct", ascending=True).reset_index(drop=True)
print(df.sort_values("Engagement_Rate_pct", ascending=False)[["Post_ID", "Platform", "Content_Type", "Engagement_Rate_pct"]].round(2).to_string(index=False))

labels = df["Post_ID"] + " (" + df["Platform"] + " " + df["Content_Type"] + ")"
plt.figure(figsize=(9, 5))
plt.hlines(labels, 0, df["Engagement_Rate_pct"], color="#BBBBBB", linewidth=2)
plt.plot(df["Engagement_Rate_pct"], labels, "o", color="#0072B2", markersize=9)
for y, v in enumerate(df["Engagement_Rate_pct"]):
    plt.text(v + 0.15, y, f"{v:.2f}%", va="center", fontsize=9)
plt.xlim(0, 9.5)
plt.xlabel("Engagement Rate (%)")
plt.title("Post Engagement Rate (Sorted)")
plt.grid(axis="x", linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()
