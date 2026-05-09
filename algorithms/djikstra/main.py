
def dijkstra(graph: dict[str, dict[str, int]], node_start: str):
    distances = {node: float('inf') for node in graph}
    print(type(distances))
    distances[node_start] = 0
    visited = [(0, node_start)]

    while visited:
        visited.sort()
        current_distance, current_node = visited.pop()

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                visited.append((distance, neighbor))
    return distances


graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'C': 2, 'D': 5},
    'C': {'D': 1},
    'D': {}
}
start_node = 'A'
shortest_distances = dijkstra(graph, start_node)
print(f"Shortest distances from node {start_node}: {shortest_distances}")
