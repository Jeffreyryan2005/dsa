import heapq
import time

def bidirectional_dijkstra(graph, start, end):
    start_time = time.perf_counter()
    
    if start == end:
        return [start], 0, 1, (time.perf_counter() - start_time) * 1000

    # Forward search
    pq_f = [(0, start)]
    dist_f = {node: float('inf') for node in graph.nodes}
    dist_f[start] = 0
    pred_f = {node: None for node in graph.nodes}
    
    # Backward search
    pq_b = [(0, end)]
    dist_b = {node: float('inf') for node in graph.nodes}
    dist_b[end] = 0
    pred_b = {node: None for node in graph.nodes}
    
    visited_f = set()
    visited_b = set()
    
    best_dist = float('inf')
    meeting_node = None
    nodes_explored = 0

    while pq_f and pq_b:
        # Forward step
        d_f, u_f = heapq.heappop(pq_f)
        nodes_explored += 1
        if u_f not in visited_f:
            visited_f.add(u_f)
            if u_f in visited_b:
                # Potential meeting point
                if dist_f[u_f] + dist_b[u_f] < best_dist:
                    best_dist = dist_f[u_f] + dist_b[u_f]
                    meeting_node = u_f
            
            for v, weight in graph.get_neighbors(u_f).items():
                if dist_f[u_f] + weight < dist_f[v]:
                    dist_f[v] = dist_f[u_f] + weight
                    pred_f[v] = u_f
                    heapq.heappush(pq_f, (dist_f[v], v))
                    if v in visited_b:
                        if dist_f[v] + dist_b[v] < best_dist:
                            best_dist = dist_f[v] + dist_b[v]
                            meeting_node = v

        # Backward step
        d_b, u_b = heapq.heappop(pq_b)
        nodes_explored += 1
        if u_b not in visited_b:
            visited_b.add(u_b)
            if u_b in visited_f:
                # Potential meeting point
                if dist_f[u_b] + dist_b[u_b] < best_dist:
                    best_dist = dist_f[u_b] + dist_b[u_b]
                    meeting_node = u_b
            
            for v, weight in graph.get_neighbors(u_b).items():
                if dist_b[u_b] + weight < dist_b[v]:
                    dist_b[v] = dist_b[u_b] + weight
                    pred_b[v] = u_b
                    heapq.heappush(pq_b, (dist_b[v], v))
                    if v in visited_f:
                        if dist_f[v] + dist_b[v] < best_dist:
                            best_dist = dist_f[v] + dist_b[v]
                            meeting_node = v

        # Termination condition
        if d_f + d_b >= best_dist:
            break

    if meeting_node is None:
        return None, float('inf'), nodes_explored, (time.perf_counter() - start_time) * 1000

    # Reconstruct path
    path_f = []
    curr = meeting_node
    while curr is not None:
        path_f.append(curr)
        curr = pred_f[curr]
    path_f.reverse()
    
    path_b = []
    curr = pred_b[meeting_node]
    while curr is not None:
        path_b.append(curr)
        curr = pred_b[curr]
    
    full_path = path_f + path_b
    end_time = time.perf_counter()
    
    return full_path, best_dist, nodes_explored, (end_time - start_time) * 1000
