# SET 11 - EXPERIMENT 3
# Aim: Create a treemap of Box_Office_Cr grouped by Language and Genre with
#      plotly.express.treemap() and identify the language dominating collections.
import pandas as pd
import plotly.express as px

df = pd.DataFrame({
    "Movie_ID": ["M01","M02","M03","M04","M05","M06"],
    "Genre": ["Action","Drama","Thriller","Comedy","Action","Horror"],
    "Language": ["Tamil","Hindi","Telugu","Malayalam","Hindi","Kannada"],
    "Box_Office_Cr": [420,95,160,70,310,55]
})

print("Total Box Office by Language (Cr):")
print(df.groupby("Language")["Box_Office_Cr"].sum().sort_values(ascending=False))

fig = px.treemap(
    df,
    path=["Language", "Genre"],
    values="Box_Office_Cr",
    color="Box_Office_Cr",
    color_continuous_scale="Blues",
    title="Box Office Collections (Cr) by Language and Genre"
)
fig.update_traces(textinfo="label+value+percent root")
fig.show()
