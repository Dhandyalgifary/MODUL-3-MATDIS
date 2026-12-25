import networkx as nx
import matplotlib.pyplot as plt

g = nx.Graph()
g.add_nodes_from(["Kos", "Kampus", "Fotocopy"])
g.add_edges_from([
    ("Kos", "Kampus"),
    ("Kos", "Fotocopy"),
    ("Kampus", "Fotocopy")
])

pos = {
    "Kos": (0, 1),
    "Kampus": (2, 1),
    "Fotocopy": (1, 0)
}

nx.draw(
    g, pos,
    with_labels=True,
    node_color="lightblue",
    node_size=1800,
    font_size=10,
    font_weight="bold",
    edge_color="gray",
    width=2
)

plt.title("Graf Biasa: Kos, Kampus, dan Fotocopy")
plt.axis("off")
plt.show()