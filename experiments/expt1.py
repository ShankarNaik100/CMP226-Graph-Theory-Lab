import networkx as nx
import matplotlib.pyplot as plt
fig = plt.figure(figsize=(18, 10))
ax1 = fig.add_axes([0.05, 0.55, 0.25, 0.40])
G1 = nx.Graph()
G1.add_nodes_from([0, 1, 2, 3, 4])
pos1 = {
    1: (0, 2), 
    2: (-1.9, 0.6), 
    3: (-1.2, -1.6),
    4: (1.2, -1.6), 
    0: (1.9, 0.6)
}
nx.draw(G1, pos=pos1, ax=ax1, node_color='#D8BFD8', node_size=800, with_labels=True, font_color='black', edge_color='gray')
ax1.set_title("5-Vertex Null Graph")
ax1.margins(0.20)
ax2 = fig.add_axes([0.38, 0.55, 0.25, 0.40])
G2 = nx.Graph()
G2.add_nodes_from([0, 1, 2, 3, 4, 5])
G2.add_edges_from([(0,1), (0,2), (0,3), (0,4), (0,5), (1,2), (1,3), (1,4), (1,5), (2,3), (2,4), (2,5), (3,4), (3,5), (4,5)])
pos2 = {
    1: (1, 2), 
    2: (-1, 2), 
    3: (-2, 0), 
    4: (-1, -2), 
    5: (1, -2), 
    0: (2, 0)
}
nx.draw(G2, pos=pos2, ax=ax2, node_color='#98FB98', node_size=800, with_labels=True, font_color='black', edge_color='gray')
ax2.set_title("6-Vertex Complete Graph")
ax2.margins(0.20)
ax3 = fig.add_axes([0.71, 0.55, 0.25, 0.40])
G3 = nx.Graph()
G3.add_nodes_from([0, 1, 2, 3, 4])
G3.add_edges_from([(4,3), (3,2), (2,1), (1,0)])
pos3 = {
    4: (-2, 2), 
    3: (-1, 1), 
    2: (0, 0), 
    1: (1, -1), 
    0: (2, -2)
}
nx.draw(G3, pos=pos3, ax=ax3, node_color='#B0C4DE', node_size=800, with_labels=True, font_color='black', edge_color='gray')
ax3.set_title("5-Vertex Path Graph")
ax3.margins(0.20)
ax4 = fig.add_axes([0.05, 0.05, 0.25, 0.40])
G4 = nx.Graph()
G4.add_nodes_from([0, 1, 2, 3, 4, 5, 6])
G4.add_edges_from([(0,3), (0,4), (0,5), (0,6), (1,3), (1,4), (1,5), (1,6), (2,3), (2,4), (2,5), (2,6)])
pos4 = {
    2: (-1, 1), 
    1: (-1, 0), 
    0: (-1, -1), 
    6: (1, 1.5), 
    5: (1, 0.5), 
    4: (1, -0.5), 
    3: (1, -1.5)
}
nx.draw(G4, pos=pos4, ax=ax4, node_color='#FFDEAD', node_size=800, with_labels=True, font_color='black', edge_color='gray')
ax4.set_title("Complete Bipartite Graph (3,4)")
ax4.margins(0.20)
ax5 = fig.add_axes([0.38, 0.05, 0.25, 0.40])
G5 = nx.Graph()
G5.add_nodes_from([0, 1, 2, 3, 4, 5, 6, 7])
G5.add_edges_from([(0,1), (1,2), (2,3), (3,4), (4,5), (5,6), (6,7), (7,0)])
pos5 = {
    2: (0, 2), 
    1: (1.5, 1.5), 
    0: (2, 0), 
    7: (1.5, -1.5), 
    6: (0, -2), 
    5: (-1.5, -1.5), 
    4: (-2, 0), 
    3: (-1.5, 1.5)
}
nx.draw(G5, pos=pos5, ax=ax5, node_color='#66CDAA', node_size=800, with_labels=True, font_color='black', edge_color='gray')
ax5.set_title("8-Vertex Cycle Graph")
ax5.margins(0.20)
ax6 = fig.add_axes([0.71, 0.05, 0.25, 0.40])
G6 = nx.Graph()
G6.add_nodes_from([0, 1, 2, 3, 4, 5])
G6.add_edges_from([(1,2), (2,3), (3,4), (4,5), (5,1), (0,1), (0,2), (0,3), (0,4), (0,5)])
pos6 = {
    0: (0, 0), 
    1: (0, 2), 
    2: (-1.9, 0.6), 
    3: (-1.2, -1.6),
    4: (1.2, -1.6), 
    5: (1.9, 0.6)
}
nx.draw(G6, pos=pos6, ax=ax6, node_color='#FFB6C1', node_size=800, with_labels=True, font_color='black', edge_color='gray')
ax6.set_title("6-Vertex Wheel Graph")
ax6.margins(0.20)
plt.show()
