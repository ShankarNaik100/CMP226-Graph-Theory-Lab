import networkx as nx
import matplotlib.pyplot as plt
G = nx.Graph()
pos = {
    'U': (-4, 0), 'W': (-2, 2), 'V': (-2, -2),
    'X': (2, 2), 'Z': (2, -2), 'R': (4, 0),
    'Y': (0, 0), 'S': (8, 0), 'T': (6, -2)
}
edges = [
    ('U','W','C'),('U','V','B'),('W','V','A'),('W','X','D'),('W','Y','O'),
    ('V','Y','L'),('Y','X','E'),('Y','Z','N'),('V','Z','J'),('X','R','M'),
    ('X','Z','F'),('Z','R','P'),('Z','T','K'),('R','S','I'),('R','T','G'),('S','T','H')
]
G.add_weighted_edges_from(edges)
L = nx.line_graph(G)
labels_L = {e: G[e[0]][e[1]]['weight'] for e in L.nodes()}
pos_L = nx.kamada_kawai_layout(L)
fig, ax = plt.subplots(1, 2, figsize=(15, 6), gridspec_kw={'width_ratios': [1, 1.5]})
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=600, ax=ax[0])
nx.draw_networkx_edge_labels(G, pos, edge_labels={(u,v):w for u,v,w in edges}, ax=ax[0])
ax[0].set_title("ORIGINAL GRAPH", pad=15, fontweight='bold')
nx.draw(L, pos_L, labels=labels_L, node_color='lightgreen', node_size=600, ax=ax[1])
ax[1].set_title("CONVERTED LINE GRAPH", pad=15, fontweight='bold')
plt.tight_layout()
plt.show()
