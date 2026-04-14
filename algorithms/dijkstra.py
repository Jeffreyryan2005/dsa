import heapq
import time

def dijkstra(graph, start, end):
    start_time = time.perf_counter()
    pq = [(0, start)]
    distances = {node: float('inf') for node in graph.nodes}
    distances[start] = 0
    predecessors = {node: None for node in graph.nodes}
    nodes_explored = 0

    while pq:
        current_dist, u = heapq.heappop(pq)
        nodes_explored += 1

        if u == end:
            break

        if current_dist > distances[u]:
            continue

        for v, weight in graph.get_neighbors(u).items():
            distance = current_dist + weight
            if distance < distances[v]:
                distances[v] = distance
                predecessors[v] = u
                heapq.heappush(pq, (distance, v))

    path = []
    curr = end
    while curr is not None:
        path.append(curr)
        curr = predecessors[curr]
    path.reverse()

    end_time = time.perf_counter()
    
    # If no path found
    if distances[end] == float('inf'):
        return None, float('inf'), nodes_explored, (end_time - start_time) * 1000

    return path, distances[end], nodes_explored, (end_time - start_time) * 1000
