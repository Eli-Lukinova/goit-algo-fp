import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):

    if node is None:
        return graph

    graph.add_node(node.id, color=node.color, label=node.val)

    if node.left:
        graph.add_edge(node.id, node.left.id)
        pos[node.left.id] = (x - 1 / 2 ** layer, y - 1)
        add_edges(graph, node.left, pos, x - 1 / 2 ** layer, y - 1, layer + 1)

    if node.right:
        graph.add_edge(node.id, node.right.id)
        pos[node.right.id] = (x + 1 / 2 ** layer, y - 1)
        add_edges(graph, node.right, pos, x + 1 / 2 ** layer, y - 1, layer + 1)

    return graph


def draw_tree(tree_root):

    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}

    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels,
            arrows=False, node_size=2500,
            node_color=colors)

    plt.show(block=True)


def build_heap_tree(heap_array):

    if not heap_array:
        return None

    nodes = [Node(val) for val in heap_array]

    for i in range(len(heap_array)):

        left = 2 * i + 1
        right = 2 * i + 2

        if left < len(heap_array):
            nodes[i].left = nodes[left]

        if right < len(heap_array):
            nodes[i].right = nodes[right]

    return nodes[0]


def draw_heap(heap_array):

    root = build_heap_tree(heap_array)

    if root:
        print(f"Візуалізація: {heap_array}")
        draw_tree(root)
    else:
        print("Порожня купа")


if __name__ == "__main__":

    print("=== Візуалізація бінарної купи ===")

    heap1 = [0, 4, 1, 5, 10, 3]
    draw_heap(heap1)

    input("Enter...")

    heap2 = [100, 50, 80, 30, 40, 70, 60, 20, 10]
    draw_heap(heap2)

    input("Enter...")

    heap3 = [10, 20, 30, 40, 50, 60, 70]
    draw_heap(heap3)
