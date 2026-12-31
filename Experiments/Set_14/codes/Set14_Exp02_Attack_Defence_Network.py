# SET 14 - EXPERIMENT 2
# Aim: Build a NetworkX graph linking Attack_Type to Detected_By with edge width
#      proportional to Severity, drawn with a spring layout.
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx

df = pd.DataFrame({
    "Attack_Type": ["DDoS","Phishing","Malware","Brute Force","SQL Injection","DDoS"],
    "Severity": [5,3,4,3,4,5],
    "Detected_By": ["Firewall","Email Filter","Antivirus","IDS","WAF","Firewall"]
})

agg = df.groupby(["Attack_Type", "Detected_By"])["Severity"].sum().reset_index()
print(agg.to_string(index=False))

G = nx.Graph()
for _, r in agg.iterrows():
    G.add_node(r["Attack_Type"], kind="attack")
    G.add_node(r["Detected_By"], kind="defence")
    G.add_edge(r["Attack_Type"], r["Detected_By"], weight=r["Severity"])

pos = nx.spring_layout(G, seed=10, k=2.5, iterations=150)
node_colors = ["#E45756" if G.nodes[n]["kind"] == "attack" else "#4C78A8" for n in G.nodes]
widths = [G[u][v]["weight"] * 0.8 for u, v in G.edges]

plt.figure(figsize=(10, 6.5))
nx.draw_networkx(G, pos, node_color=node_colors, node_size=2400, width=widths,
                 edge_color="#555555", font_size=8, font_weight="bold", font_color="white")
edge_labels = {(u, v): f"Sev={G[u][v]['weight']}" for u, v in G.edges}
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
plt.margins(0.18)
plt.title("Attack Type to Defence Layer Network (Edge Width ~ Total Severity)")
plt.axis("off")
plt.tight_layout()
plt.show()
