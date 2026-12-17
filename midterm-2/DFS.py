def dfs_recursive(graph, start):
    visited = [False] * len(graph)
    order = []
    def visit(node):
        if visited[node]:
            return
        visited[node] = True
        order.append(node)
        for neighbor, _ in graph[node]:
            visit(neighbor)
    visit(start)
    return order

def dfs_iterative(graph, start):
    visited = [False] * len(graph)
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        if visited[node]:
            continue

        visited[node] = True
        order.append(node)

        for neighbor, _ in graph[node]:
            if not visited[neighbor]:
                stack.append(neighbor)
    return order

if __name__ == "__main__":
    graph = [
        [(1, 4), (2, 1)],
        [(2, 6)],
        [(0, 4), (1, 1), (3, 2)],
        [],
    ]
    print("Ռեկուրսիվ DFS-ի հերթականությունը՝", dfs_recursive(graph, 0))
    print("Ստեկով DFS-ի հերթականությունը՝", dfs_iterative(graph, 0))
    node_count = 5000
    path_graph = [[(node + 1, 1)] for node in range(node_count - 1)]
    path_graph.append([])

    print("\n5000 գագաթով շղթա")
    try:
        recursive_order = dfs_recursive(path_graph, 0)
        print("Ռեկուրսիվ DFS-ի այցելած գագաթների քանակը՝", len(recursive_order))
    except RecursionError:
        print("Ռեկուրսիվ DFS՝ RecursionError (ռեկուրսիայի խորության սահման)։")

    iterative_order = dfs_iterative(path_graph, 0)
    print("Ստեկով DFS-ի այցելած գագաթների քանակը՝", len(iterative_order))
    print("Առաջին գագաթը՝", iterative_order[0])
    print("Վերջին գագաթը՝", iterative_order[-1])