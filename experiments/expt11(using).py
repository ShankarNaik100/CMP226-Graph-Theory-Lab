import networkx as nx
import matplotlib.pyplot as plt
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
    color_map = {
        'V1': 'red',
        'V2': 'lightgreen', 
        'V3': 'lightblue',
        'V4': 'red',
        'V5': 'lightgreen',
        'V6': 'yellow',
        'V7': 'lightgreen',
        'V8': 'lightblue'
    }
    colored_nodes = [color_map[node] for node in G.nodes()]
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
