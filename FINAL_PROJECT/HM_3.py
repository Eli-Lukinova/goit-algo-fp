import heapq


def dijkstra(graph, start):

    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    parents = {start: None}

    pq = [(0, start)]

    while pq:

        current_distance, current_node = heapq.heappop(pq)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:

            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                parents[neighbor] = current_node
                heapq.heappush(pq, (new_distance, neighbor))

    return distances, parents


def get_path(parents, target):

    if target not in parents:
        return []

    path = []
    node = target

    while node is not None:
        path.append(node)
        node = parents.get(node)

    return list(reversed(path))


def main():

    print("=== Алгоритм Дейкстри ===\n")

    graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 1), ('D', 5)],
        'C': [('D', 8), ('E', 10)],
        'D': [('E', 2), ('F', 6)],
        'E': [('F', 2)],
        'F': []
    }

    start_vertex = 'A'

    distances, parents = dijkstra(graph, start_vertex)

    print(f"{'Вершина':<10} {'Відстань':<10} {'Шлях'}")
    print("-" * 40)

    for vertex in sorted(graph.keys()):

        if distances[vertex] == float('inf'):
            print(f"{vertex:<10} {'∞':<10} недосяжна")
        else:
            path = ' → '.join(get_path(parents, vertex))
            print(f"{vertex:<10} {distances[vertex]:<10} {path}")

    return distances, parents


if __name__ == "__main__":

    distances, parents = main()

    print("\nНайкоротший шлях A → F:",
          ' → '.join(get_path(parents, 'F')))

    print("Відстань A → F:", distances['F'])