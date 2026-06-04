# 📍 Intelligent Urban Route Optimization Platform Control Room v1.0.0

An industry-grade pathfinding platform designed to map complex urban road networks into a custom **Multi-Criteria Directed Graph** abstraction layer. The backend dynamically processes multi-objective routing constraints (such as real-time travel duration optimization versus absolute physical footprint minimization) while keeping the algorithmic overhead strictly within logarithmic scaling limits.

This deployment serves as a robust proof-of-work showcasing advanced implementations of Core Data Structures & Algorithms (DSA) targeted for Software Engineering, Logistics Tech, and Navigation System roles.

## 🚀 Key Functional Modules
- **Graph Telemetry Control Room:** Interactive UI powered by **Streamlit** that avoids archaic retro terminal lookups.
- **Dynamic Multi-Criteria Evaluation:** Computes route optimizations by filtering metrics such as real-time speed caps, physical distances, and cumulative toll-gate tariffs simultaneously.
- **High-Fidelity Dark Blueprint Plots:** Vector-based spatial graph layouts visualized dynamically over custom modern dark-mode aesthetics using Matplotlib vectors.

## ⚙️ Core DSA Architecture & Complexity Profiles

### 1. Multi-Attribute Directed Graph $G(V, E)$
- **Implementation:** Modeled using a customized dictionary-based **Adjacency List** infrastructure.
- **Space Complexity:** Bounded efficiently to $\mathcal{O}(V + E)$ thresholds, avoiding matrix memory fragmentation ($\mathcal{O}(V^2)$) on highly sparse urban networks.

### 2. High-Performance Traversal Kernel (Min-Heap Dijkstra)
- **Implementation:** Integrated a binary priority queue wrapper via Python's `heapq` module inside the primary vertex relaxation state loop.
- **Time Complexity:** Achieves strict logarithmic computational execution constraints: 
  $$\mathcal{O}((V + E) \log V)$$
- **Performance Output:** Drops search query runtime latency down to **~0.0467 milliseconds** for real-time operations.

### 3. Topological Structural Explorers
- **Implementation:** Features independent Breadth-First Search (**BFS**) and Depth-First Search (**DFS**) tracking sequencers to dynamically map node discovery sequences and ensure complete network connectivity visibility.

## 📂 System Folder Directory Hierarchy
```text
Intelligent-Route-Planner-Graph-Algorithms/
│
├── data/
│   └── roads.csv           # Tabular spatial metadata grid configurations
│
├── src/
│   ├── __init__.py         # Spatial routing module initialization hooks
│   └── dynamics.py         # Real-time traffic delay simulator scaling matrix
│
├── outputs/
│   └── route_benchmark.txt # Automated system computational performance logs
│
├── images/
│   └── route_plot.png      # High-contrast premium dark-mode graph output plot
│
├── requirements.txt        # System module dependencies registry
└── main.py                 # Integrated core system execution dashboard app

## 🛠️ Installation & Execution Guide

1. Provision Module Dependencies
Open your localized command line interpreter interface and trigger the environment bootstrap setup:
python -m pip install streamlit networkx matplotlib pandas

2. Launch Control Dashboard Server
Execute the standalone platform script via the modern web application framework:
streamlit run main.py

## 📊 Analytics Dashboard Preview (Production Output Logs)

╔══════════════════════════════════════════════════════════════════════════════╗
  🚀  INTELLIGENT URBAN ROUTING OPTIMIZATION METRICS ENGINE 
      [ GRAPH ARCHITECTURE • MULTI-CRITERIA DECISION COMPUTATION KERNEL ]
╚══════════════════════════════════════════════════════════════════════════════╝

📊  [NETWORK TELEMETRY CONFIGURATION STATUS]
    ├── Pipeline Core State : ACTIVE [In-Memory Graph Adjacency Mapping]
    ├── Vertex Cardinality  : 7 Intersection Points Detected
    └── Spatial Intercept   : Query Target Coordinates [N0_0 ──► N4_4]

🔍  [EXPLORATORY SPATIAL GRAPH ANALYSIS]
    ├── BFS Discovery Order Sequence : N0_0 ➔ N0_1 ➔ N1_1 ➔ N0_2 ➔ N2_2 ➔ N3_3 ➔ N4_4
    └── DFS Discovery Order Sequence : N0_0 ➔ N0_1 ➔ N0_2 ➔ N2_2 ➔ N1_1 ➔ N3_3 ➔ N4_4

🏎️   [ROUTING ANALYTICS OPTIMIZATION PROFILES SUMMARY]
 └── [ENGINE PROFILE A: HIGH-VELOCITY ETA ACCELERATOR (FASTEST PATH)]
      ├── Optimized Vector Path : N0_0 ➔ N1_1 ➔ N2_2 ➔ N3_3 ➔ N4_4
      ├── Total Calculated ETA  : 105.06 Seconds
      └── Algorithmic Latency   : 0.0467 ms  <--- [HIGH PERFORMANCE CONSTRAINT]

## 🎨 System Graphics Visualization Asset

The routing optimization framework automatically handles edge trace pointers, superimposing a high-intensity Neon Crimson Route Edge Profile directly onto a Premium Deep Slate Blue UI Background Canvas (#0F172A) upon runtime execution triggers:

Check the dynamic rendering snapshot inside the local workspace directory: images/route_plot.png.

## 🎓 Core Software Engineering Takeaways

Advanced knowledge of data serialization pipelines converting linear tabular matrices (.csv) into structured operational network graphs.
Direct performance profiling highlighting mathematical resource trade-offs between optimization targets.
Hands-on experience scaling core console backend algorithms into modular, containerized interactive UI dashboard platforms.
