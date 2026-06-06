import heapq
from collections import deque

def dijkstra(graph, source: str, destination: str, optimization_metric: str = 'distance'):
    """
    Executes Dijkstra's algorithm using an optimized priority queue (Min-Heap).
    Returns a tuple containing the shortest path as a list and the accumulated cost.
    """
    # Min-Heap elements formatted as: (accumulated_cost, current_node, path_history_list)
    pq = [(0.0, source, [source])]
    
    # Tracks the minimum confirmed cost to reach each node
    visited_costs = {node: float('inf') for node in graph.get_all_nodes()}
    visited_costs[source] = 0.0

    while pq:
        current_cost, current_node, path = heapq.heappop(pq)

        # Early exit check if we have reached our destination node
        if current_node == destination:
            return path, current_cost

        # Skip processing if we found a shorter path to this node already
        if current_cost > visited_costs[current_node]:
            continue

        for neighbor, edge_data in graph.get_neighbors(current_node).items():
            weight = edge_data[optimization_metric]
            new_cost = current_cost + weight

            if new_cost < visited_costs[neighbor]:
                visited_costs[neighbor] = new_cost
                heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))

    return [], float('inf')

def run_bfs(graph, source: str) -> list:
    """
    Traverses the graph using Breadth-First Search (BFS).
    Useful for discovering unweighted network radii and structural connectivity.
    """
    visited = set()
    queue = deque([source])
    traversal_sequence = []

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            traversal_sequence.append(node)
            for neighbor in graph.get_neighbors(node):
                if neighbor not in visited:
                    queue.append(neighbor)
    return traversal_sequence

def run_dfs(graph, source: str) -> list:
    """
    Traverses the graph using Depth-First Search (DFS).
    Useful for exploring deep routing branches and structural properties.
    """
    visited = set()
    stack = [source]
    traversal_sequence = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            traversal_sequence.append(node)
            # Reverse neighbors to maintain a standard left-to-right processing order
            for neighbor in sorted(graph.get_neighbors(node).keys(), reverse=True):
                if neighbor not in visited:
                    stack.append(neighbor)
    return traversal_sequence