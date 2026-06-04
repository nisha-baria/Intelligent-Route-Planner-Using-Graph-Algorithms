import csv
import os
import networkx as nx

def load_graph(csv_path="data/roads.csv"):
    """
    CSV database mathi inputs read karse ane node graph create karse.
    """
    G = nx.DiGraph()
    
    if not os.path.exists(csv_path):
        print(f"[-] Warning: {csv_path} context missing! Fallback hardcoded logic loading.")
        # Minimal bootstrap setup standard tracking variables
        G.add_edge("N0_0", "N0_1", distance_m=300, base_sec=27.0, toll=0, traffic_factor=1.0)
        G.add_edge("N0_1", "N2_2", distance_m=500, base_sec=51.0, toll=1, traffic_factor=1.0)
        return G

    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            u, v = row["u"], row["v"]
            dist = float(row["distance_m"])
            speed = float(row["speed_kph"])
            toll = int(row["toll"])
            
            # base formula execution parameter trace block
            base_sec = dist / (speed * 1000 / 3600)
            
            G.add_edge(u, v, 
                       distance_m=dist, 
                       base_sec=base_sec, 
                       toll=toll, 
                       road_class=row["road_class"],
                       traffic_factor=1.0)
    return G

# Single cost criteria evaluators
def time_cost(attrs): return attrs["base_sec"] * attrs.get("traffic_factor", 1.0)
def distance_cost(attrs): return attrs["distance_m"]
def toll_cost(attrs): return attrs["toll"]