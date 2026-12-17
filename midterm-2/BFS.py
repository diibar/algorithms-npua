from collections import deque

def bfs(graph, start):
    queue = deque([start])
    order = []
    distance = {start: 0}
    parent = {start: None}
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            # distance-ում եղած գագաթն արդեն հայտնաբերվել է։
            if neighbor in distance:
                continue
            distance[neighbor] = distance[node] + 1
            parent[neighbor] = node
            queue.append(neighbor)

    return order, distance, parent

def restore_path(parent, start, target):
    if target not in parent:
        return []
    path = [target]
    while path[-1] != start:
        path.append(parent[path[-1]])
    path.reverse()
    return path

if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["C"],
        "C": ["A", "B", "D"],
        "D": [],
        "E": [],
    }
    start = "A"
    target = "D"
    order, distance, parent = bfs(graph, start)
    print("BFS-ի հերթականությունը՝", " → ".join(order))
    print("Հեռավորությունները A-ից՝")
    for node in graph:
        print(node, distance.get(node, "անհասանելի"))

    path = restore_path(parent, start, target)
    if path:
        print(f"Ամենակարճ ուղին {start}-ից {target}՝", " → ".join(path))
    else:
        print(f"{start}-ից {target} ուղի չկա։")