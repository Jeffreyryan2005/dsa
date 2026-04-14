import time
import heapq

def contraction_hierarchies(graph, start, end):
    """
    Simplified Contraction Hierarchies (CH) implementation.
    In a real CH, we would pre-process the graph to add shortcuts.
    This placeholder simulates the query phase on a pre-processed graph.
    For this project, it will demonstrate the concept of node ordering.
    """
    start_time = time.perf_counter()
    
    # Simulate node ordering (arbitrary for this demo)
    node_order = {node: i for i, node in enumerate(graph.nodes)}
    
    # Query phase: Bidirectional Dijkstra only moving to higher-order nodes
    pq_f = [(0, start)]
    dist_f = {node: float('inf') for node in graph.nodes}
    dist_f[start] = 0
    pred_f = {node: None for node in graph.nodes}
    
    pq_b = [(0, end)]
    dist_b = {node: float('inf') for node in graph.nodes}
    dist_b[end] = 0
    pred_b = {node: None for node in graph.nodes}
    
    best_dist = float('inf')
    meeting_node = None
    nodes_explored = 0

    while pq_f or pq_b:
        if pq_f:
            d_f, u_f = heapq.heappop(pq_f)
            nodes_explored += 1
            if d_f <= dist_f[u_f]:
                for v, weight in graph.get_neighbors(u_f).items():
                    if node_order[v] > node_order[u_f]: # Only move 'up' the hierarchy
                        if dist_f[u_f] + weight < dist_f[v]:
                            dist_f[v] = dist_f[u_f] + weight
                            pred_f[v] = u_f
                            heapq.heappush(pq_f, (dist_f[v], v))
        
        if pq_b:
            d_b, u_b = heapq.heappop(pq_b)
            nodes_explored += 1
            if d_b <= dist_b[u_b]:
                for v, weight in graph.get_neighbors(u_b).items():
                    if node_order[v] > node_order[u_b]: # Only move 'up' the hierarchy
                        if dist_b[u_b] + weight < dist_b[v]:
                            dist_b[v] = dist_b[u_b] + weight
                            pred_b[v] = u_b
                            heapq.heappush(pq_b, (dist_b[v], v))

    # Find meeting point
    for node in graph.nodes:
        if dist_f[node] + dist_b[node] < best_dist:
            best_dist = dist_f[node] + dist_b[node]
            meeting_node = node

    if meeting_node is None:
        # Fallback to Dijkstra if CH query fails (due to lack of shortcuts in this simplified version)
        from .dijkstra import dijkstra
        return dijkstra(graph, start, end)

    # Reconstruct path (simplified)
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
