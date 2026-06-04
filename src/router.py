import heapq

def custom_dijkstra_engine(G, src, dst, objective="time"):
    """
    Min-Heap structure use karine standard optimal calculations perform kare che.
    """
    from src.graph_loader import time_cost, distance_cost, toll_cost
    
    cost_mapping = {"time": time_cost, "distance": distance_cost, "money": toll_cost}
    cost_fn = cost_mapping.get(objective, time_cost)
    
    # Heap setup state: (cumulative_cost, target_node, path_array_history)
    priority_queue = [(0.0, src, [src])]
    visited_nodes = {}
    
    while priority_queue:
        current_cost, current_node, current_path = heapq.heappop(priority_queue)
        
        if current_node == dst:
            return current_path, current_cost
            
        if current_node in visited_nodes and visited_nodes[current_node] <= current_cost:
            continue
        visited_nodes[current_node] = current_cost
        
        if current_node not in G:
            continue
            
        for neighbor in G.neighbors(current_node):
            edge_attributes = G[current_node][neighbor]
            computed_weight = cost_fn(edge_attributes)
            
            if neighbor not in visited_nodes:
                heapq.heappush(priority_queue, 
                               (current_cost + computed_weight, neighbor, current_path + [neighbor]))
                
    return None, float('inf')