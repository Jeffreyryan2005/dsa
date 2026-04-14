import streamlit as st
import pandas as pd
from graph import Graph
from algorithms.dijkstra import dijkstra
from algorithms.astar import astar
from algorithms.bidirectional import bidirectional_dijkstra
from algorithms.contraction import contraction_hierarchies
from utils.helpers import format_path, create_comparison_table

# Page configuration
st.set_page_config(page_title="Smart Route Planner", layout="wide")

st.title("📍 Smart Route Planner")
st.markdown("""
This application demonstrates various graph-based shortest path algorithms used in modern navigation systems.
Compare performance, nodes explored, and path accuracy across different implementations.
""")

# Load graph data
@st.cache_resource
def load_graph():
    return Graph.from_json('data/graph.json')

graph = load_graph()
node_list = sorted(list(graph.nodes.keys()))

# Sidebar controls
st.sidebar.header("Navigation Settings")
start_node = st.sidebar.selectbox("Start Node", node_list, index=0)
end_node = st.sidebar.selectbox("End Node", node_list, index=len(node_list)-1)

algorithm_options = [
    "Dijkstra",
    "A*",
    "Bidirectional Dijkstra",
    "Contraction Hierarchies (Simplified)",
    "Compare All"
]
selected_algo = st.sidebar.selectbox("Select Algorithm", algorithm_options)

if selected_algo == "A*":
    h_weight = st.sidebar.slider("Heuristic Weight (A*)", 0.0, 2.0, 1.0, 0.1)
else:
    h_weight = 1.0

run_button = st.sidebar.button("Find Shortest Path")

# Main content area
if run_button:
    if start_node == end_node:
        st.warning("Start and end nodes are the same!")
    else:
        results = []
        
        algos_to_run = []
        if selected_algo == "Compare All":
            algos_to_run = [
                ("Dijkstra", dijkstra),
                ("A*", lambda g, s, e: astar(g, s, e, h_weight)),
                ("Bidirectional Dijkstra", bidirectional_dijkstra),
                ("Contraction Hierarchies", contraction_hierarchies)
            ]
        else:
            if selected_algo == "Dijkstra":
                algos_to_run = [("Dijkstra", dijkstra)]
            elif selected_algo == "A*":
                algos_to_run = [("A*", lambda g, s, e: astar(g, s, e, h_weight))]
            elif selected_algo == "Bidirectional Dijkstra":
                algos_to_run = [("Bidirectional Dijkstra", bidirectional_dijkstra)]
            elif selected_algo == "Contraction Hierarchies (Simplified)":
                algos_to_run = [("Contraction Hierarchies", contraction_hierarchies)]

        for name, func in algos_to_run:
            path, dist, nodes, time_ms = func(graph, start_node, end_node)
            results.append({
                "Algorithm": name,
                "Distance": round(dist, 2) if dist != float('inf') else "N/A",
                "Nodes Explored": nodes,
                "Time (ms)": round(time_ms, 4),
                "Path": format_path(path)
            })

        # Display results
        if len(results) == 1:
            res = results[0]
            col1, col2, col3 = st.columns(3)
            col1.metric("Distance", res["Distance"])
            col2.metric("Nodes Explored", res["Nodes Explored"])
            col3.metric("Execution Time", f"{res['Time (ms)']} ms")
            
            st.subheader("Optimal Path")
            st.info(res["Path"])
        else:
            st.subheader("Algorithm Comparison")
            comparison_df = pd.DataFrame(results)
            st.table(comparison_df[["Algorithm", "Distance", "Nodes Explored", "Time (ms)"]])
            
            st.subheader("Detailed Paths")
            for res in results:
                with st.expander(f"Path for {res['Algorithm']}"):
                    st.write(res["Path"])

else:
    st.info("Select start and end nodes from the sidebar and click 'Find Shortest Path' to begin.")

# Graph Visualization (Simplified representation)
st.divider()
st.subheader("Graph Topology")
st.write("The current dataset contains 10 nodes and 14 edges representing a small city grid.")
# In a real app, we could use networkx and matplotlib to draw the graph here.
# For this version, we'll keep it clean and focus on the algorithm outputs.
