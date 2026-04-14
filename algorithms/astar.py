import heapq
import time
import math

def astar(graph, start, end, heuristic_weight=1.0):
    start_time = time.perf_counter()
    
    def heuristic(u, v):
        coord_u = graph.get_coordinates(u)
        coord_v = graph.get_coordinates(v)
        return math.sqrt((coord_u[0] - coord_v[0])**2 + (coord_u[1] - coord_v[1])**2) * heuristic_weight

    pq = [(0 + heuristic(start, end), 0, start)]
    g_scores = {node: float('inf') for node in graph.nodes}
    g_scores[start] = 0
    predecessors = {node: None for node in graph.nodes}
    nodes_explored = 0

    while pq:
        f_score, g_score, u = heapq.heappop(pq)
        nodes_explored += 1

        if u == end:
            break

        if g_score > g_scores[u]:
            continue

        for v, weight in graph.get_neighbors(u).items():
            tentative_g_score = g_score + weight
            if tentative_g_score < g_scores[v]:
                g_scores[v] = tentative_g_score
                predecessors[v] = u
                f_score = tentative_g_score + heuristic(v, end)
                heapq.heappush(pq, (f_score, tentative_g_score, v))

    path = []
    curr = end
    while curr is not None:
        path.append(curr)
        curr = predecessors[curr]
    path.reverse()

    end_time = time.perf_counter()
    
    if g_scores[end] == float('inf'):
        return None, float('inf'), nodes_explored, (end_time - start_time) * 1000

    return path, g_scores[end], nodes_explored, (end_time - start_time) * 1000
