# Smart Route Planner

## Project Overview

This project implements a **Smart Route Planner**, a graph-based navigation system designed to compute the shortest path between two nodes in a given graph. Inspired by the backend systems of popular mapping services like Google Maps, this application provides a robust platform for comparing the performance and characteristics of various shortest-path algorithms. It is built as a Data Structures & Algorithms project, ideal for demonstrating proficiency in efficient algorithm design and implementation.

## Features

*   **Shortest Path Computation**: Accurately calculates the shortest path between any two selected nodes.
*   **Algorithm Comparison**: Allows side-by-side comparison of multiple pathfinding algorithms.
*   **Performance Metrics**: Displays key metrics for each algorithm, including:
    *   **Total Distance**: The cumulative weight of the edges along the shortest path.
    *   **Path**: The sequence of nodes from the start to the end.
    *   **Nodes Explored**: The number of graph nodes visited during the algorithm's execution, indicating efficiency.
    *   **Execution Time**: The time taken by the algorithm to find the path, measured in milliseconds.
*   **Graceful Error Handling**: Manages invalid inputs and edge cases robustly.
*   **Correctness Assurance**: Ensures accurate pathfinding for all valid graph configurations.
*   **Interactive UI**: A clean and professional user interface built with Streamlit for easy interaction and visualization of results.

## Implemented Algorithms

This project includes implementations of several prominent shortest-path algorithms, each optimized for performance and clarity:

1.  **Dijkstra's Algorithm (Min-Heap Based)**:
    *   A classic algorithm for finding the shortest paths between nodes in a graph, which may have non-negative edge weights. This implementation uses a min-priority queue (min-heap) for efficient selection of the next node to visit.
    *   **Key Metric**: Guarantees the shortest path in graphs with non-negative edge weights.

2.  **A* Search Algorithm (with Heuristic Tuning)**:
    *   An extension of Dijkstra's algorithm that uses a heuristic function to guide its search, making it more efficient for many practical applications. The heuristic estimates the cost from the current node to the goal node.
    *   **Key Metric**: Often significantly faster than Dijkstra's for large graphs by prioritizing promising paths.
    *   **Advanced Feature**: Includes a tunable heuristic weight to observe its impact on performance and path optimality.

3.  **Bidirectional Dijkstra's Algorithm**:
    *   Runs two Dijkstra searches simultaneously: one forward from the start node and one backward from the end node. The search stops when the two frontiers meet.
    *   **Key Metric**: Can be significantly faster than unidirectional Dijkstra, especially in graphs where the shortest path is relatively short compared to the graph's diameter.

4.  **Contraction Hierarchies (Simplified)**:
    *   A sophisticated speed-up technique for shortest-path queries on large static graphs. This implementation provides a simplified conceptual structure, demonstrating the principle of pre-processing (though not fully implemented with actual shortcut creation) and a query phase that prioritizes higher-order nodes.
    *   **Key Metric**: Represents an advanced approach for very fast query times on real-world road networks.

## Project Structure

The project adheres to a strict and modular structure for maintainability and clarity:

```
route_planner/
│
├── main.py                 # Streamlit UI and algorithm execution logic
├── graph.py                # Graph data structure and loading from JSON
├── algorithms/
│   ├── dijkstra.py         # Dijkstra's shortest path algorithm
│   ├── astar.py            # A* search algorithm
│   ├── bidirectional.py    # Bidirectional Dijkstra's algorithm
│   └── contraction.py      # Simplified Contraction Hierarchies
│
├── data/
│   └── graph.json          # Sample graph dataset in JSON format
│
├── utils/
│   └── helpers.py          # Utility functions (e.g., path formatting, table creation)
│
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## Setup Instructions

To set up and run the Smart Route Planner locally, follow these steps:

1.  **Clone the repository** (or download the project files):
    ```bash
    git clone <repository_url>
    cd route_planner
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Streamlit application**:
    ```bash
    streamlit run main.py
    ```

    This will open the application in your web browser.

## Example Output

*(Screenshot placeholder: A screenshot showing the Streamlit UI with results for a pathfinding query, including the comparison table and detailed path information, will be inserted here.)*

## Screenshots

*(Placeholder for additional screenshots, e.g., showing heuristic tuning or different algorithm outputs.)*
