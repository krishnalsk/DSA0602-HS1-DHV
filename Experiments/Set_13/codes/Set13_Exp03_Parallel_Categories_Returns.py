# SET 13 - EXPERIMENT 3
# Aim: Build a parallel categories diagram with plotly.express.parallel_categories()
#      showing Category -> Returned -> Return_Reason.
import pandas as pd
import plotly.express as px

df = pd.DataFrame({
    "Category": ["Fashion","Electronics","Fashion","Home","Electronics","Beauty"],
    "Returned": ["Yes","No","Yes","No","Yes","No"],
    "Return_Reason": ["Size Issue","None","Quality","None","Damaged","None"]
})

print(df.groupby(["Category", "Returned", "Return_Reason"]).size().reset_index(name="Count").to_string(index=False))

fig = px.parallel_categories(
    df,
    dimensions=["Category", "Returned", "Return_Reason"],
    title="E-commerce Return Pathways: Category -> Returned -> Return Reason"
)
fig.show()
