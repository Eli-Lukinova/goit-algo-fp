import matplotlib.pyplot as plt

class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def build_positions(root):
    """
    Присвоює координати:
    x — по inorder (ліва → корінь → права)
    y — глибина (рівень дерева)
    """
    pos = {}
    x_counter = [0]

    def dfs(node, depth):
        if not node:
            return

        dfs(node.left, depth + 1)

        pos[node] = (x_counter[0], -depth)
        x_counter[0] += 1

        dfs(node.right, depth + 1)

    dfs(root, 0)
    return pos


def collect_edges(node, edges=None):
    if edges is None:
        edges = []
    if not node:
        return edges

    if node.left:
        edges.append((node, node.left))
        collect_edges(node.left, edges)

    if node.right:
        edges.append((node, node.right))
        collect_edges(node.right, edges)

    return edges


def draw_tree(root):
    pos = build_positions(root)
    edges = collect_edges(root)

    plt.figure(figsize=(10, 6))

    # edges
    for parent, child in edges:
        x1, y1 = pos[parent]
        x2, y2 = pos[child]
        plt.plot([x1, x2], [y1, y2], "k-", linewidth=1)

    # nodes
    xs = []
    ys = []
    labels = []

    for node, (x, y) in pos.items():
        xs.append(x)
        ys.append(y)
        labels.append(node.val)

    plt.scatter(xs, ys, s=800, color="skyblue", edgecolors="black")

    for node, (x, y) in pos.items():
        plt.text(x, y, str(node.val),
                 ha="center", va="center",
                 fontsize=12, fontweight="bold")

    plt.title("Ідеальне вирівняне бінарне дерево")
    plt.axis("off")
    plt.show()


root = Node(0)
root.left = Node(4)
root.right = Node(1)

root.left.left = Node(5)
root.left.right = Node(10)

root.right.left = Node(3)
root.right.right = Node(8)

draw_tree(root)