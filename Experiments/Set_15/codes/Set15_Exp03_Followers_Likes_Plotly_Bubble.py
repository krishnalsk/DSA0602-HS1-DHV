# SET 15 - EXPERIMENT 3
# Aim: Create a bubble chart with plotly.express.scatter() of Followers_K (log_x=True)
#      against Likes, with size showing Shares and colour showing Platform.
import pandas as pd
import plotly.express as px

df = pd.DataFrame({
    "Post_ID": ["P01","P02","P03","P04","P05","P06"],
    "Platform": ["Instagram","YouTube","Instagram","X","YouTube","LinkedIn"],
    "Followers_K": [250,820,250,120,820,60],
    "Likes": [18500,42000,9200,3100,26500,2400],
    "Shares": [1200,3500,450,900,2200,260]
})

print(df.to_string(index=False))

fig = px.scatter(
    df,
    x="Followers_K",
    y="Likes",
    size="Shares",
    color="Platform",
    text="Post_ID",
    log_x=True,
    size_max=45,
    title="Followers (log10) vs Likes (Size = Shares, Colour = Platform)"
)
fig.update_traces(textposition="top center")
fig.show()
