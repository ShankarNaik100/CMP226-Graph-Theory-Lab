import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import itertools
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
axes[0].set_title("Graph G1", fontsize=14)
nx.draw(G2, pos, ax=axes[1], with_labels=True, node_size=600, 
        node_color="#1f78b4", font_color="black")
axes[1].set_title("Graph G2", fontsize=14)
axes[0].set_axis_off()
axes[1].set_axis_off()
plt.tight_layout()
plt.show(block=False) 
def check_vertices(g1, g2):
    v1, v2 = g1.number_of_nodes(), g2.number_of_nodes()
    print(f"1. Vertices : G1: {v1}, G2: {v2}")
    return v1 == v2
def check_edges(g1, g2):
    e1, e2 = g1.number_of_edges(), g2.number_of_edges()
    print(f"2. Edges    : G1: {e1}, G2: {e2}")
    return e1 == e2
def check_degrees(g1, g2):
    deg1 = sorted([d for n, d in g1.degree()])
    deg2 = sorted([d for n, d in g2.degree()])
    print(f"3. Degrees  : G1: {deg1}")
    print(f"               G2: {deg2}")
    return deg1 == deg2
def get_all_cycles(g):
    nodes = list(g.nodes())
    n = len(nodes)
    all_cycles = []
    for k in range(3, n + 1):
        for subset in itertools.combinations(nodes, k):
            first_node = subset[0]
            remaining_nodes = subset[1:]
            for perm in itertools.permutations(remaining_nodes):
                path = (first_node,) + perm
                is_valid_cycle = True
                for i in range(k):
                    u = path[i]
                    v = path[(i + 1) % k]
                    if not g.has_edge(u, v):
                        is_valid_cycle = False
                        break
                if is_valid_cycle and path[1] < path[-1]:
                    all_cycles.append(list(path))
    return all_cycles
def check_cycles(g1, g2):
    cycle_g1 = get_all_cycles(g1)
    print("Cycles of G1 : ")
    print("Total cycles of G1 : ", len(cycle_g1))
    counts_g1 = {}
    for i in range(3, g1.number_of_nodes() + 1):
        count = 0
        for j in range(len(cycle_g1)):
            if(len(cycle_g1[j]) == i):
                count = count + 1
        counts_g1[i] = count
        print("cycle of length ", i , " : " , count)
    print("\n----------------------")
    cycle_g2 = get_all_cycles(g2)
    print("Cycles of G2 : ")
    print("Total cycles of G2 : ", len(cycle_g2))
    counts_g2 = {}
    for i in range(3, g2.number_of_nodes() + 1):
        count = 0
        for j in range(len(cycle_g2)):
            if(len(cycle_g2[j]) == i):
                count = count + 1
        counts_g2[i] = count
        print("cycle of length ", i , " : " , count)
    match = counts_g1 == counts_g2
    return match
v_match = check_vertices(G1, G2)
e_match = check_edges(G1, G2)
d_match = check_degrees(G1, G2)
c_match = check_cycles(G1, G2)
if v_match and e_match and d_match and c_match:
    print("G1 and G2 are Isomorphic.")
else:
    print("G1 and G2 are NOT Isomorphic.")
plt.show()
