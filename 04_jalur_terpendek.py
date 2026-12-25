import networkx as nx
import matplotlib.pyplot as plt

# Membuat graf berbobot
g = nx.Graph()

# Contoh jarak dalam kilometer; sesuaikan dengan jarak sebenarnya
g.add_weighted_edges_from([
    ("Kos", "Kampus", 4),
    ("Kos", "Fotocopy", 2),
    ("Kampus", "Fotocopy", 3)
])

# Menentukan titik awal dan tujuan
awal = "Kos"
tujuan = "Kampus"

# Menghitung jalur terpendek menggunakan algoritma Dijkstra
jalur = nx.shortest_path(
    g,
    source=awal,
    target=tujuan,
    weight="weight",
    method="dijkstra"
)

total_jarak = nx.shortest_path_length(
    g,
    source=awal,
    target=tujuan,
    weight="weight",
    method="dijkstra"
)

print("Titik awal :", awal)
print("Tujuan     :", tujuan)
print("Jalur terpendek:", " -> ".join(jalur))
print("Total jarak:", total_jarak, "km")

pos = {
    "Kos": (0, 1),
    "Kampus": (2, 1),
    "Fotocopy": (1, 0)
}

edge_jalur = list(zip(jalur[:-1], jalur[1:]))
warna_edge = [
    "red" if (u, v) in edge_jalur or (v, u) in edge_jalur else "gray"
    for u, v in g.edges()
]

nx.draw(
    g, pos,
    with_labels=True,
    node_color="lightgreen",
    node_size=1800,
    font_size=10,
    font_weight="bold",
    edge_color=warna_edge,
    width=2
)

# Menampilkan bobot pada setiap sisi
labels = nx.get_edge_attributes(g, "weight")
nx.draw_networkx_edge_labels(g, pos, edge_labels=labels)

plt.title(f"Jalur Terpendek {awal} ke {tujuan} ({total_jarak} km)")
plt.axis("off")
plt.show()