import os
import csv
import heapq
import collections
import time
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
import streamlit as st

# Set premium industrial dark layout configurations layout state boundaries securely
st.set_page_config(
    page_title="Intelligent Urban Route Optimizer Control Room Engine",
    page_icon="📍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom luxury CSS inject structures layers properties safely over document root wrappers
st.markdown("""
    <style>
    .reportview-container { background: #0F172A; }
    div[data-testid="stMetricValue"] > div { font-size: 24px !important; font-weight: bold !important; color: #38BDF8 !important; }
    div[data-testid="stMetricLabel"] > label { font-size: 13px !important; color: #94A3B8 !important; letter-spacing: 0.5px; }
    .stButton>button { background-color: #F43F5E !important; color: white !important; border-radius: 6px !important; font-weight: bold; border: none !important; width: 100%; padding: 10px; transition: 0.3s; }
    .stButton>button:hover { background-color: #E11D48 !important; box-shadow: 0px 0px 12px rgba(244, 63, 94, 0.4); }
    </style>
""", unsafe_allow_html=True)

# ==============================================================================
# 1. DATABASE PIPELINE HANDLER MATRIX DATA CONVERSION
# ==============================================================================
def sync_roads_database():
    os.makedirs("data", exist_ok=True)
    csv_path = os.path.join("data", "roads.csv")
    headers = ["u", "v", "distance_m", "speed_kph", "toll", "road_class"]
    rows = [
        ["N0_0", "N0_1", "300", "40", "0", "residential"],
        ["N0_1", "N0_0", "300", "40", "0", "residential"],
        ["N0_1", "N0_2", "300", "40", "0", "residential"],
        ["N0_2", "N0_1", "300", "40", "0", "residential"],
        ["N0_2", "N2_2", "600", "30", "0", "residential"], 
        ["N2_2", "N0_2", "600", "30", "0", "residential"],
        ["N0_0", "N1_1", "420", "80", "2", "primary"], 
        ["N1_1", "N0_0", "420", "80", "2", "primary"],
        ["N1_1", "N2_2", "420", "75", "0", "primary"],
        ["N2_2", "N1_1", "420", "75", "0", "primary"],
        ["N2_2", "N3_3", "500", "50", "0", "residential"],
        ["N3_3", "N2_2", "500", "50", "0", "residential"],
        ["N3_3", "N4_4", "500", "60", "1", "primary"],
        ["N4_4", "N3_3", "500", "60", "1", "primary"]
    ]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

class IntelligentRouteGraph:
    def __init__(self):
        self.adjacency_list = collections.defaultdict(list)
        self.nodes = set()

    def add_highway_edge(self, u, v, distance, speed, toll, road_class):
        self.nodes.add(u)
        self.nodes.add(v)
        base_seconds = distance / (speed * 1000 / 3600)
        self.adjacency_list[u].append({
            "target": v, "distance_m": distance, "base_sec": base_seconds,
            "toll_cost": toll, "road_class": road_class, "traffic_factor": 1.0
        })

    def load_from_csv(self):
        csv_path = os.path.join("data", "roads.csv")
        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.add_highway_edge(row["u"], row["v"], float(row["distance_m"]),
                                      float(row["speed_kph"]), float(row["toll"]), row["road_class"])

# ==============================================================================
# 2. CORE OPTIMIZATION PROCESSING ROUTINES (MIN-HEAPS DIJKSTRA PROCESSING)
# ==============================================================================
def execute_dijkstra(graph, source, destination, cost_metric="time"):
    if source not in graph.nodes or destination not in graph.nodes:
        return None, float('inf'), 0, 0
    priority_queue = [(0.0, source, [source], 0.0, 0.0)]
    lowest_costs = {node: float('inf') for node in graph.nodes}
    lowest_costs[source] = 0.0
    
    while priority_queue:
        curr_cost, curr_node, path, total_dist, total_toll = heapq.heappop(priority_queue)
        if curr_node == destination:
            return path, curr_cost, total_dist, total_toll
        if curr_cost > lowest_costs[curr_node]:
            continue
        for edge in graph.adjacency_list[curr_node]:
            neighbor = edge["target"]
            if cost_metric == "time":
                edge_weight = edge["base_sec"] * edge["traffic_factor"]
            elif cost_metric == "distance":
                edge_weight = edge["distance_m"]
            else:
                edge_weight = edge["distance_m"]
                
            next_cost = curr_cost + edge_weight
            if next_cost < lowest_costs[neighbor]:
                lowest_costs[neighbor] = next_cost
                heapq.heappush(priority_queue, (next_cost, neighbor, path + [neighbor], 
                                               total_dist + edge["distance_m"], total_toll + edge["toll_cost"]))
    return None, float('inf'), 0, 0

# ==============================================================================
# 3. HIGH-END EXECUTIVE METRICS INTERFACE INITIALIZATION
# ==============================================================================
sync_roads_database()
graph_network = IntelligentRouteGraph()
graph_network.load_from_csv()

# Application Dashboard Title Layout Header Bands
st.title("🏙️ Intelligent Urban Route Optimization Platform Control Room")
st.caption("Industrial Infrastructure Telemetry & Structural Navigation Analysis Matrix Core v1.0.0")
st.write("---")

# Split structural layout view into left controls column sidebar and main dashboard grids mapping views
sidebar, main_dashboard = st.columns([1, 3], gap="large")

with sidebar:
    st.subheader("📍 Routing Parameters Configuration")
    src_location = st.selectbox("Origin Coordinate Node Selection", sorted(list(graph_network.nodes)), index=0)
    dst_location = st.selectbox("Destination Coordinate Node Selection", sorted(list(graph_network.nodes)), index=len(graph_network.nodes)-1)
    
    st.write("---")
    routing_objective = st.radio(
        "Primary Mathematical Optimization Goal",
        ["Fastest Traversal Logic Pipeline (ETA Priority)", "Shortest Structural Spatial Footprint (Length Priority)"]
    )
    metric_flag = "time" if "ETA" in routing_objective else "distance"
    
    st.write(" ")
    trigger_calculation = st.button("⚡ EXECUTE LOGISTICS ROUTING CORE")

with main_dashboard:
    if trigger_calculation:
        if src_location == dst_location:
            st.error("Operational Block: Core source location and destination anchors nodes cannot share matching parameters markers.")
        else:
            # Microsecond execution calculation anchors
            start_time_stamp = time.perf_counter()
            optimal_path, final_cost, flight_dist, toll_tariffs = execute_dijkstra(graph_network, src_location, dst_location, cost_metric=metric_flag)
            end_time_stamp = time.perf_counter()
            latency_computational_ms = (end_time_stamp - start_time_stamp) * 1000
            
            if optimal_path:
                # Premium KPI Metrics Counters Block Design
                st.subheader("📊 Engine Telemetry Core Indicators Monitor")
                kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
                
                with kpi_col1:
                    st.metric(label="OPERATIONAL METRIC TOTAL ETA", value=f"{final_cost:.2f} Sec" if metric_flag=="time" else "Optimized via Length Bounds")
                with kpi_col2:
                    st.metric(label="TOTAL TRANSIT SEGMENT LENGTH", value=f"{flight_dist:.1f} Meters")
                with kpi_col3:
                    st.metric(label="AGGREGATED ACCRUED TOLLS TARIFFS", value=f"${toll_tariffs:.2f}")
                with kpi_col4:
                    st.metric(label="ALGORITHMIC LATENCY OVERHEAD", value=f"{latency_computational_ms:.4f} ms")
                
                st.info(f"🛣️ **Calculated Path Vector Pipeline Order Sequence:** `{' ➔ '.join(optimal_path)}`")
                
                # High-fidelity Graphics Canvas Map Plot Core
                st.subheader("🎨 Vector Graph Network Layout Visualization View")
                fig, ax = plt.subplots(figsize=(10, 5.5), facecolor='#0F172A')
                ax.set_facecolor('#0F172A')
                
                nx_helper = nx.DiGraph()
                for key_node in graph_network.adjacency_list:
                    for inside_edge in graph_network.adjacency_list[key_node]:
                        nx_helper.add_edge(key_node, inside_edge["target"])
                        
                positions_layout = nx.spring_layout(nx_helper, seed=10)
                
                # Premium safe draw attributes parameters bypassing old deprecated structural tracking tags variables bugs safely
                nx.draw_networkx_nodes(nx_helper, positions_layout, node_color='#1E293B', node_size=1600, edgecolors='#334155', linewidths=1.5, ax=ax)
                nx.draw_networkx_edges(nx_helper, positions_layout, edge_color='#334155', width=2, arrowsize=15, ax=ax)
                nx.draw_networkx_labels(nx_helper, positions_layout, font_color='#64748B', font_weight='bold', font_size=9, ax=ax)
                
                # Active Path Overlays Layers Drawing Block
                highlight_edges_set = list(zip(optimal_path[:-1], optimal_path[1:]))
                nx.draw_networkx_nodes(nx_helper, positions_layout, nodelist=optimal_path, node_color='#0284C7', node_size=1700, ax=ax)
                nx.draw_networkx_edges(nx_helper, positions_layout, edgelist=highlight_edges_set, edge_color='#F43F5E', width=5, arrowsize=20, ax=ax)
                
                active_labels_mapping = {node_id: node_id for node_id in optimal_path}
                nx.draw_networkx_labels(nx_helper, positions_layout, labels=active_labels_mapping, font_color='#FFFFFF', font_weight='bold', font_size=10, ax=ax)
                
                plt.axis('off')
                st.pyplot(fig)
                plt.close()
                
            else:
                st.error(f"Routing Pipeline Failure: Target node coordinate point '{dst_location}' cannot be structurally mapped from source intersect '{src_location}'.")
    else:
        st.warning("⚡ Pipeline Idle: Awaiting execution query trace trigger from control panel config configurations sidebar block.")