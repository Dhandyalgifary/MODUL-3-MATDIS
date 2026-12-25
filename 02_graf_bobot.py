import networkx as nx
import matplotlib.pyplot as plt

# Membuat graf berbobot
g = nx.Graph()

# Contoh bobot jarak (km); silakan sesuaikan dengan jarak sebenarnya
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

nx.draw(
    g, pos,
    with_labels=True,
    node_color="lightgreen",
    node_size=1800,
    font_size=10,
    font_weight="bold",
    edge_color="gray",
    width=2
)

# Menampilkan bobot pada setiap sisi
labels = nx.get_edge_attributes(g, "weight")
nx.draw_networkx_edge_labels(g, pos, edge_labels=labels)

plt.title("Graf Berbobot: Jarak Antar Lokasi (km)")
plt.axis("off")
plt.show()
