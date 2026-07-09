import networkx as nx
import matplotlib.pyplot as plt
G1 = nx.Graph()
nodes = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']
G1.add_nodes_from(nodes)
edges = [
    ('a', 'b'), ('a', 'i'), 
    ('b', 'i'), ('b', 'h'), ('b', 'c'),
    ('i', 'h'), ('i', 'f'),
    ('h', 'c'),
    ('c', 'g'), ('c', 'd'),
    ('g', 'f'), ('g', 'd'),
    ('f', 'd'), ('f', 'e'),
    ('d', 'e')
]
G1.add_edges_from(edges)
pos = {
    'a': (0, 1), 'b': (1, 2), 'i': (1, 0), 'h': (2, 1),
    'c': (3, 2), 'g': (3.2, 0.9), 'f': (4, 0.2), 
    'd': (5, 2), 'e': (5, 0.2)
}
spanning_edges = [
    ('a', 'b'), ('b', 'c'), ('c', 'd'), ('d', 'e'), 
    ('e', 'f'), ('f', 'i'), ('i', 'h'), ('c', 'g')
]
G_spanning = nx.Graph()
G_spanning.add_nodes_from(nodes) 
G_spanning.add_edges_from(spanning_edges)
induced_nodes = ['b', 'c', 'd', 'g', 'h']
G_induced = nx.Graph()
G_induced.add_nodes_from(induced_nodes)
for u, v in G1.edges():
    if u in induced_nodes and v in induced_nodes:
        G_induced.add_edge(u, v)
edge_subset = [('c', 'd'), ('d', 'f'), ('f', 'g'), ('g', 'c')]
G_edge_induced = nx.Graph()
edge_induced_nodes = set()
for u, v in edge_subset:
    edge_induced_nodes.add(u)
    edge_induced_nodes.add(v)
G_edge_induced.add_nodes_from(edge_induced_nodes)
G_edge_induced.add_edges_from(edge_subset)
fig, axes = plt.subplots(2, 2, figsize=(14, 12))
axes = axes.flatten() 
options = {
    "node_color": "skyblue",
    "node_size": 900,
    "edgecolors": "black",     
    "linewidths": 1.5,         
    "font_weight": "bold",
    "font_color": "black",
    "with_labels": True,
    "font_size": 14
}
nx.draw(G1, pos, ax=axes[0], **options)
axes[0].set_title("1. Original Graph", fontsize=16, fontweight='bold')
nx.draw(G_spanning, pos, ax=axes[1], **options)
axes[1].set_title("2. Spanning Subgraph", fontsize=16, fontweight='bold')
nx.draw(G_induced, pos, ax=axes[2], **options)
axes[2].set_title("3. Induced Subgraph", fontsize=16, fontweight='bold')
nx.draw(G_edge_induced, pos, ax=axes[3], **options)
axes[3].set_title("4. Edge Induced Subgraph", fontsize=16, fontweight='bold')
for ax in axes:
    ax.set_axis_off()
fig.text(0.02, 0.96, "Output Analysis (Manual Subgraph Logic):", fontsize=20, fontweight='bold', fontfamily='sans-serif')
plt.tight_layout(rect=[0, 0, 1, 0.95]) 
plt.show()
