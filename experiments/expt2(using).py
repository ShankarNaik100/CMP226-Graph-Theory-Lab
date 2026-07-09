import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(16, 8))
pos = {}
for i in range(1, 9):
    angle = np.pi/2 + np.pi/8 - (i-1) * np.pi/4
    pos[i] = (np.cos(angle), np.sin(angle))
G1 = nx.Graph()
G1.add_nodes_from(range(1, 9))
for i in range(1, 9):
    G1.add_edge(i, (i % 8) + 1)         
    G1.add_edge(i, ((i + 1) % 8) + 1)   
    G1.add_edge(i, ((i + 3) % 8) + 1)   
G2 = nx.Graph()
G2.add_nodes_from(range(1, 9))
for i in range(1, 9):
    G2.add_edge(i, (i % 8) + 1)         
    G2.add_edge(i, ((i + 2) % 8) + 1)   
    G2.add_edge(i, ((i + 3) % 8) + 1)   
nx.draw(G1, pos, ax=axes[0], with_labels=True, node_size=600, 
        node_color="#1f78b4", font_color="black")
axes[0].set_title("Graph G1 (Fixed)", fontsize=14)
nx.draw(G2, pos, ax=axes[1], with_labels=True, node_size=600, 
        node_color="#1f78b4", font_color="black")
axes[1].set_title("Graph G2", fontsize=14)
axes[0].set_axis_off()
axes[1].set_axis_off()
plt.tight_layout()
plt.show()
is_iso = nx.is_isomorphic(G1, G2)
if is_iso == False: 
    print("G1 and G2 are not Isomorphic")
else :
    print("G1 and G2 are Isomorphic")
