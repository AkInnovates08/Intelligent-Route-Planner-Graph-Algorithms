class Graph:
    """
    Production-grade Graph structure using an Adjacency List representation.
    Supports directed edge configurations with customizable distances and speed parameters.
    """
    def __init__(self):
        # Master lookup tracking: { source_node: { neighbor_node: {distance: float, time: float} } }
        self.adjacency_list = {}
        # Tracks human-readable metadata labels for specific sector nodes
        self.node_metadata = {}

    def add_node(self, node_id: str, label: str = ""):
        if node_id not in self.adjacency_list:
            self.adjacency_list[node_id] = {}
            self.node_metadata[node_id] = label or node_id

    def add_edge(self, source: str, destination: str, distance: float, speed_limit: float):
        """
        Connects two nodes with an edge. Calculates real-world traversal time 
        using the physics formula: Time = Distance / Speed.
        """
        self.add_node(source)
        self.add_node(destination)
        
        # Calculate time weight: Hours converted to minutes
        traversal_time = (distance / speed_limit) * 60.0
        
        self.adjacency_list[source][destination] = {
            'distance': distance,
            'speed_limit': speed_limit,
            'time': round(traversal_time, 2)
        }

    def get_neighbors(self, node_id: str) -> dict:
        return self.adjacency_list.get(node_id, {})

    def get_all_nodes(self) -> list:
        return list(self.adjacency_list.keys())