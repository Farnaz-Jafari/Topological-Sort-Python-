Title: Topological Sort Algorithm (Python)

Description:

This Python code implements a topological sort algorithm for directed acyclic graphs (DAGs). A topological sort is a linear ordering of vertices in a DAG such that for every directed edge (u, v), vertex u comes before vertex v in the ordering. This is useful in various applications, such as scheduling tasks with dependencies or resolving compilation order in software projects.

Features:

    Efficient implementation using Depth-First Search (DFS)
    Detects cycles in the graph, returning "IMPOSSIBLE" if a cycle is found (DAG requirement)

Installation:

This code is a standalone Python script and doesn't require any specific installation steps.

Usage:

    1. Save the code: Save the provided code as a Python file (e.g., topological_sort.py).

    2. Run the script:
        Open a terminal or command prompt.
        Navigate to the directory where you saved the script.
        Run the following command:
            python topological_sort.py
            
    3. Input:
        The script will prompt you to enter the number of vertices (n) and the number of edges (m) in the graph.
        For each edge, provide the source and destination vertices (separated by space).
        Example input:
        5 4
        1 2
        2 3
        3 1
        4 5

    4. Output:
        The script will print either a topological order of the vertices (one per line) or "IMPOSSIBLE" if a cycle is detected.
        Example:
          5 4
          1 2
          2 3
          3 1
          4 5
          output: IMPOSSIBLE
