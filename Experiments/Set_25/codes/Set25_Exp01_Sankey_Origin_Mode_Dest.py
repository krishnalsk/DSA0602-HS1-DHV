# SET 25 - EXPERIMENT 1
# Aim: Build a Sankey diagram with plotly.graph_objects.Sankey showing shipment
#      weight flowing from Origin_Hub to Mode to Destination.
import pandas as pd
import plotly.graph_objects as go

df = pd.DataFrame({
    "Shipment_ID": ["SH1","SH2","SH3","SH4","SH5","SH6"],
    "Origin_Hub": ["Chennai","Mumbai","Chennai","Delhi","Mumbai","Delhi"],
    "Destination": ["Delhi","Kolkata","Bengaluru","Guwahati","Delhi","Chennai"],
    "Mode": ["Rail","Road","Road","Air","Rail","Road"],
    "Weight_kg": [1200,800,450,150,1500,950]
})

origins = [f"Origin: {x}" for x in df["Origin_Hub"].unique()]
modes = [f"Mode: {x}" for x in df["Mode"].unique()]
dests = [f"Dest: {x}" for x in df["Destination"].unique()]
nodes = origins + modes + dests
idx = {name: i for i, name in enumerate(nodes)}

l1 = df.groupby(["Origin_Hub", "Mode"])["Weight_kg"].sum().reset_index()
l2 = df.groupby(["Mode", "Destination"])["Weight_kg"].sum().reset_index()

sources = [idx[f"Origin: {r['Origin_Hub']}"] for _, r in l1.iterrows()] + [idx[f"Mode: {r['Mode']}"] for _, r in l2.iterrows()]
targets = [idx[f"Mode: {r['Mode']}"] for _, r in l1.iterrows()] + [idx[f"Dest: {r['Destination']}"] for _, r in l2.iterrows()]
values = l1["Weight_kg"].tolist() + l2["Weight_kg"].tolist()

fig = go.Figure(go.Sankey(
    node=dict(pad=18, thickness=20, label=nodes),
    link=dict(source=sources, target=targets, value=values)
))
fig.update_layout(title_text="Logistics Weight Flow (Origin Hub -> Mode -> Destination)", font_size=12)
fig.show()

print("Corridor Weights (kg):")
print(df.sort_values("Weight_kg", ascending=False)[["Shipment_ID", "Origin_Hub", "Mode", "Destination", "Weight_kg"]].to_string(index=False))
