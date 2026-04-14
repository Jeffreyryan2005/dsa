import json
import math

class Graph:
    def __init__(self):
        self.nodes = {}  # id: (x, y)
        self.adj = {}    # id: {neighbor: weight}

    def add_node(self, node_id, x, y):
        self.nodes[node_id] = (x, y)
        if node_id not in self.adj:
            self.adj[node_id] = {}

    def add_edge(self, u, v, weight):
        if u in self.nodes and v in self.nodes:
            self.adj[u][v] = weight
            self.adj[v][u] = weight  # Undirected graph

    def get_neighbors(self, node_id):
        return self.adj.get(node_id, {})

    def get_coordinates(self, node_id):
        return self.nodes.get(node_id)

    def get_distance(self, u, v):
        # Euclidean distance as heuristic
        coord_u = self.nodes.get(u)
        coord_v = self.nodes.get(v)
        if coord_u and coord_v:
            return math.sqrt((coord_u[0] - coord_v[0])**2 + (coord_u[1] - coord_v[1])**2)
        return float('inf')

    @classmethod
    def from_json(cls, filepath):
        graph = cls()
        with open(filepath, 'r') as f:
            data = json.load(f)
            for node in data['nodes']:
                graph.add_node(node['id'], node['x'], node['y'])
            for edge in data['edges']:
                graph.add_edge(edge['from'], edge['to'], edge['weight'])
        return graph
