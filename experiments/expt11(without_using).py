import matplotlib.pyplot as plt
from collections import defaultdict
import networkx as nx
def greedy_coloring(edges, nodes):
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    color_map = {}
    for node in nodes:
        used_colors = {color_map[neighbor] for neighbor in adj[node] if neighbor in color_map}
        color = 0
        while color in used_colors:
            color += 1
        color_map[node] = color
    return color_map
def draw_graph_coloring():
    G = nx.Graph()
    edges = [
        ('V1', 'V2'), ('V1', 'V3'), ('V1', 'V5'),
        ('V2', 'V4'), ('V2', 'V8'),
        ('V3', 'V4'), ('V3', 'V5'), ('V3', 'V6'),
        ('V4', 'V6'), ('V4', 'V7'), ('V4', 'V8'),
        ('V5', 'V6'),
        ('V6', 'V7'),
        ('V7', 'V8')
    ]
    nodes = ['V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7', 'V8']
    G.add_edges_from(edges)
    pos = {
        'V1': (0, 2),
        'V2': (3, 2),
        'V3': (0.8, 1),
        'V4': (3, 1),
        'V5': (-0.5, 0),
        'V6': (1, 0),
        'V7': (3.2, 0),
        'V8': (4.5, 1)
    }
    numeric_colors = greedy_coloring(edges, nodes)
    color_palette = ['red', 'lightgreen', 'lightblue', 'yellow', 'orange', 'purple']
    final_color_map = {node: color_palette[color_idx] for node, color_idx in numeric_colors.items()}
    print("Chromatic Number is:", len(set(final_color_map.values())))
    print("Color Map:")
    for node, color in final_color_map.items():
        print(f"  {node}: {color}")
    colored_nodes = [final_color_map[node] for node in G.nodes()]
    plt.figure(figsize=(14, 6))
    plt.subplot(1, 2, 1)
    nx.draw(G, pos, with_labels=True, 
            node_color="pink", 
            node_size=1500, 
            edge_color="gray", 
            font_size=12, 
            font_weight="bold",
            edgecolors="black") 
    plt.title("Original Graph", fontsize=14, fontweight="bold")
    plt.subplot(1, 2, 2)
    nx.draw(G, pos, with_labels=True, 
            node_color=colored_nodes, 
            node_size=1500, 
            edge_color="gray", 
            font_size=12, 
            font_weight="bold",
            edgecolors="black")
    plt.title("Colored Graph", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()
draw_graph_coloring()
