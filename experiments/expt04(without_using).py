import math
import textwrap
import matplotlib.pyplot as plt
class Graph:
    def __init__(self):
        self.nodes = []
        self.edges = {}
    def add_nodes_from(self, names):
        self.nodes = names
        for n in names:
            self.edges[n] = []
    def add_edge(self, u, v):
        self.edges[u].append(v)
        self.edges[v].append(u)
    def copy(self):
        g = Graph()
        g.nodes = self.nodes[:]
        g.edges = {k: v[:] for k, v in self.edges.items()}
        return g
def make_graph(seq):
    names = ["V" + str(i + 1) for i in range(len(seq))]
    G = Graph()
    G.add_nodes_from(names)
    data = [[names[i], seq[i]] for i in range(len(seq))]
    steps = []
    while True:
        data.sort(key=lambda x: x[1], reverse=True)
        done = True
        for x in data:
            if x[1] != 0:
                done = False
                break
        if done:
            break
        node = data[0][0]
        d = data[0][1]
        if d >= len(data):
            print("Degree sequence is not graphical")
            return None, None
        new_data = []
        new_data.append([node, 0])
        for i in range(1, len(data)):
            n = data[i][0]
            deg = data[i][1]
            if i <= d:
                if deg == 0:
                    print("Degree sequence is not graphical")
                    return None, None
                G.add_edge(node, n)
                deg = deg - 1
            if deg < 0:
                print("Degree sequence is not graphical")
                return None, None
            new_data.append([n, deg])
        data = new_data
        rem = []
        for x in data:
            if x[1] > 0:
                rem.append(x[1])
        if rem == []:
            rem = [0]
        steps.append([G.copy(), rem])
    return G, steps
def circular_layout(nodes):
    n = len(nodes)
    pos = {}
    for i, node in enumerate(nodes):
        angle = 2 * math.pi * i / n
        pos[node] = (math.cos(angle), math.sin(angle))
    return pos
def draw_one(ax, G, pos, step, rem):
    for u in G.edges:
        for v in G.edges[u]:
            x1, y1 = pos[u]
            x2, y2 = pos[v]
            ax.plot([x1, x2], [y1, y2], color="black")
    for node in G.nodes:
        x, y = pos[node]
        ax.scatter(x, y, s=900, color="pink", edgecolors="black")
        ax.text(x, y, node, ha="center", va="center", weight="bold")
    seq_text = "[" + ", ".join(str(x) for x in rem) + "]"
    rem_text = textwrap.fill("Remaining sequence: " + seq_text, width=28)
    ax.set_title("Step " + str(step), fontsize=15, pad=26)
    ax.text(0.5, 1.03, rem_text, transform=ax.transAxes, ha="center", va="bottom", fontsize=11)
    ax.axis("off")
def show_steps(G, steps):
    if steps is None:
        return
    pos = circular_layout(G.nodes)
    total = len(steps)
    cols = math.ceil(math.sqrt(total))
    rows = math.ceil(total / cols)
    fig, ax = plt.subplots(rows, cols, figsize=(6 * cols, 5 * rows))
    if total == 1:
        ax = [ax]
    elif hasattr(ax, "flat"):
        ax = list(ax.flat)
    for i in range(total):
        draw_one(ax[i], steps[i][0], pos, i + 1, steps[i][1])
    for i in range(total, len(ax)):
        ax[i].remove()
    plt.show()
seq = list(map(int, input("Enter degree sequence separated by space: ").split()))
G, steps = make_graph(seq)
show_steps(G, steps)
