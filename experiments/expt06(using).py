import networkx as nx
import matplotlib.pyplot as plt
G = nx.Graph()
edges_data = [
    (0, 1, 4),
    (0, 7, 8),
    (1, 2, 8),
    (1, 7, 11),
    (2, 3, 7),
    (2, 8, 2),
    (2, 5, 4),
    (3, 4, 9),
    (3, 5, 14),
    (4, 5, 10),
    (5, 6, 2),
    (6, 7, 1),
    (6, 8, 6),
    (7, 8, 7)
]
G.add_weighted_edges_from(edges_data)
pos = {
    0: (0, 1),
    1: (1, 2),
    2: (2, 2),
    3: (3, 2),
    4: (4, 1),
    5: (3, 0),
    6: (2, 0),
    7: (1, 0),
    8: (2, 1)
}
edges_gen = nx.algorithms.tree.mst.kruskal_mst_edges(G, minimum=True, data=True)
steps = []
mst_edges = []
cost = 0
steps.append(([], 0))
for u, v, d in edges_gen:
    w = d['weight']
    mst_edges.append((u, v, w))
    cost += w
    steps.append((mst_edges.copy(), cost))
cols = 3
rows = (len(steps) + 2) // 3
plt.figure(figsize=(15, 6 * rows)) 
for i, (current_mst_edges, current_cost) in enumerate(steps):
    ax = plt.subplot(rows, cols, i + 1)
    nx.draw_networkx_nodes(G, pos, node_color="lightgray", edgecolors="black", node_size=700)
    nx.draw_networkx_labels(G, pos, font_weight="bold")
    nx.draw_networkx_edges(G, pos, edge_color="lightgray", style="dashed")
    if current_mst_edges:
        edge_list = [(u, v) for u, v, w in current_mst_edges]
        nx.draw_networkx_edges(G, pos, edgelist=edge_list, edge_color="black", width=2.5)
        edge_labels = {(u, v): w for u, v, w in current_mst_edges}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color="red", font_weight="bold")
    ax.set_title(f"Step {i}\nCost = {current_cost}", fontsize=14, fontweight="bold", pad=15)
    ax.margins(0.15) 
    plt.axis("off")
plt.tight_layout(pad=3.0) 
plt.show()
print("\nFinal MST Edges (Kruskal's Algorithm):")
print("-" * 40)
for u, v, w in mst_edges:
    print(f"Edge: {u} - {v} | Weight: {w}")
print("-" * 40)
print(f"Total Minimum Cost: {cost}")
