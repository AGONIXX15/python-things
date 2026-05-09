import heapq

def dijkstra(graph: dict[str, dict[str,float]], start_node: str, finish_node: str):
    visited: set = set()

    distances: dict[str, float] = {g: float("inf") for g in graph}
    distances[start_node] = 0
    heap: list[tuple[float,str]] = [(0,start_node)]
    
    while heap:

        current_distance, current_node = heapq.heappop(heap)

        if current_node in visited:
            continue

        visited.add(current_node)

        for neighbor, weight in graph[current_node].items():

            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap,(distance, neighbor))
    
    return distances[finish_node]

graph = {
   "A": {"B": 3, "C": 3},
   "B": {"A": 3, "D": 3.5, "E": 2.8},
   "C": {"A": 3, "E": 2.8, "F": 3.5},
   "D": {"B": 3.5, "E": 3.1, "G": 10},
   "E": {"B": 2.8, "C": 2.8, "D": 3.1, "G": 7},
   "F": {"G": 2.5, "C": 3.5},
   "G": {"F": 2.5, "E": 7, "D": 10},
}
print(dijkstra(graph,"A","C"))

