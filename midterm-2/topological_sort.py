from collections import deque

def topological_sort(graph):
    """Ստանում է հարևանության ցուցակ, որտեղ ամեն գագաթ առանձին բանալի է։"""
    indegree = {node: 0 for node in graph}
    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] += 1
    queue = deque(node for node in graph if indegree[node] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != len(graph):
        raise ValueError("Գրաֆում կա ուղղորդված ցիկլ։")
    return order

if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["E", "D", "C"],
        "C": ["D", "G"],
        "D": ["F", "G", "E"],
        "E": ["H"],
        "F": ["H"],
        "G": ["H"],
        "H": [],
    }
    print("Տոպոլոգիական հերթականություն՝", ", ".join(topological_sort(graph)))

    cyclic_graph = {"A": ["B"], "B": ["C"], "C": ["A"]}
    try:
        topological_sort(cyclic_graph)
    except ValueError as error:
        print("Տոպոլոգիական սորտավորումն անհնար է։", error)