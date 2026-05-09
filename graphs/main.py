import heapq


def djikstra(graph: dict[str, dict[str, int]], start: str) -> dict[str, int | float]:
    distances: dict[str, int | float] = {
        node: float("inf") for node in graph.keys()}
    distances[start] = 0
    heap: list[tuple[str, int]] = [(start, 0)]
    while heap:
        node, curr_distance = heapq.heappop(heap)
        if curr_distance > distances[node]:
            continue

        for neighboor, weight in graph[node].items():
            new_distance: int | float = curr_distance + weight
            if new_distance < distances[neighboor]:
                distances[neighboor] = new_distance
                heapq.heappush(heap, (neighboor, new_distance))
    return distances


grafo = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2, 'Z': 6},
    'E': {'C': 10, 'D': 2, 'Z': 3},
    'Z': {'D': 6, 'E': 3}
}

print(djikstra(grafo, 'A'))
