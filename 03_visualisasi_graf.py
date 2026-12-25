import networkx as nx
import matplotlib.pyplot as plt

# Visualisasi graf tiga lokasi secara terpisah
g = nx.Graph()

g.add_weighted_edges_from([
    ("Kos", "Kampus", 4),
    ("Kos", "Fotocopy", 2),
    ("Kampus", "Fotocopy", 3)
])

pos = {
    "Kos": (0, 1),
    "Kampus": (2, 1),
    "Fotocopy": (1, 0)
}

plt.figure(figsize=(8, 5))

nx.draw_networkx_nodes(
    g, pos,
    node_color="lightskyblue",
    node_size=2200,
    edgecolors="black"
)
nx.draw_networkx_labels(
    g, pos,
    font_size=11,
    font_weight="bold"
)
nx.draw_networkx_edges(
    g, pos,
    width=2.5,
    edge_color="dimgray"
)
nx.draw_networkx_edge_labels(
    g, pos,
    edge_labels=nx.get_edge_attributes(g, "weight"),
    font_size=10
)

plt.title("Visualisasi Graf Kos - Kampus - Fotocopy")
plt.axis("off")
plt.tight_layout()
plt.show()
