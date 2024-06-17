def topological_sort(n, edges):
    graph = {}
    for i in range(1, n + 1):
        graph[i] = []

    for u, v in edges:
        graph[u].append(v)

    visited = {}
    recursion_stack = {}

    for i in range(1, n + 1):
        visited[i] = False
        recursion_stack[i] = False

    stack = []

    # perform DFS for each vertex
    for v in range(1, n + 1):
        if not visited[v]:
            if DFS(graph, v, visited, recursion_stack, stack):
                return "impossible"

    return stack


# ---------------------------------------------------------------------

def DFS(graph, v, visited, recursion_stack, stack):
    visited[v] = True
    recursion_stack[v] = True  # used to identify cycles

    # if true, then there is a cycle -> impossible to perform topological sort
    for neighbor in graph[v]:
        if not visited[neighbor]:
            if DFS(graph, neighbor, visited, recursion_stack, stack):
                return True
        elif recursion_stack[neighbor]:
            return True

    recursion_stack[v] = False
    stack.insert(0, v)
    return False

# ----------------------------------------------------------------------

n, m = map(int, input().strip().split())
edges = [tuple(map(int, input().strip().split())) for _ in range(m)]

topological_order = topological_sort(n, edges)

if topological_order == "impossible":
    print("IMPOSSIBLE")
else:
    print("Topological Sort:")
    print(" ".join(map(str, topological_order)))
