import matplotlib.pyplot as plt
import math
n = 9
edges = [
    (0, 1, 4), (0, 7, 8), (1, 2, 8), (1, 7, 11),
    (2, 3, 7), (2, 8, 2), (2, 5, 4), (3, 4, 9),
    (3, 5, 14), (4, 5, 10), (5, 6, 2), (6, 7, 1),
    (6, 8, 6), (7, 8, 7)
]
edges.sort(key=lambda x: x[2])
mst_edges = []
steps = []
cost = 0
steps.append(([], 0))
adj = {i: [] for i in range(n)}
def has_path(u, v, visited):
    if u == v:
        return True
    visited.add(u)
    for nei in adj[u]:
        if nei not in visited:
            if has_path(nei, v, visited):
                return True
    return False
for u, v, w in edges:
    if not has_path(u, v, set()):
        mst_edges.append((u, v, w))
        cost += w
        adj[u].append(v)
        adj[v].append(u)
        steps.append((mst_edges.copy(), cost))
        if len(mst_edges) == n - 1:
            break
pos = {
    0: (0, 1), 1: (1, 2), 2: (2, 2), 3: (3, 2),
    4: (4, 1), 5: (3, 0), 6: (2, 0), 7: (1, 0), 8: (2, 1)
}
cols = 3
rows = math.ceil(len(steps) / cols)
plt.figure(figsize=(15, 6 * rows))
for i, (edges_list, c) in enumerate(steps):
    ax = plt.subplot(rows, cols, i + 1)
    for u, v, w in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        plt.plot([x1, x2], [y1, y2], color='lightgray', linestyle='dashed', zorder=1)
    for node in pos:
        x, y = pos[node]
        plt.scatter(x, y, color='lightgray', edgecolors='black', s=700, zorder=3)
        plt.text(x, y, str(node), ha='center', va='center', fontweight='bold', zorder=4)
    for u, v, w in edges_list:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        plt.plot([x1, x2], [y1, y2], color='black', linewidth=2.5, zorder=2)
        plt.text((x1+x2)/2, (y1+y2)/2, str(w), color='red', fontweight='bold', zorder=5)
    plt.title(f"Step {i}\nCost = {c}", fontsize=14, fontweight="bold", pad=15)
    plt.axis("off")
plt.tight_layout(pad=3.0)
plt.show()
print("\nMST Edges:")
for u, v, w in mst_edges:
    print(f"{u} - {v} : {w}")
print("Total Cost:", cost)
