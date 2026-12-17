from heapq import heappop, heappush
from math import inf

def dijkstra(graph, start):
    for edges in graph:
        for _, weight in edges:
            if weight < 0:
                raise ValueError("Դեկստրայի ալգորիթմը պահանջում է ոչ բացասական կշիռներ։")

    dist = [inf] * len(graph)
    prev = [None] * len(graph)
    dist[start] = 0
    queue = [(0, start)]

    while queue:
        current_dist, node = heappop(queue)
        if current_dist > dist[node]:
            continue
        for neighbor, weight in graph[node]:
            new_dist = current_dist + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = node
                heappush(queue, (new_dist, neighbor))
    return dist, prev

def restore_path(dist, prev, target):
    if dist[target] == inf:
        return []
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path

if __name__ == "__main__":
    graph = [
        [(1, 4), (2, 1)],
        [(3, 1)],
        [(1, 2), (3, 5)],
        [(4, 3)],
        [],
    ]

    start, target = 0, 4
    dist, prev = dijkstra(graph, start)
    print(f"Ամենակարճ հեռավորությունները {start}-ից՝", dist)

    path = restore_path(dist, prev, target)
    if path:
        print(f"Ամենակարճ ուղին {start}-ից {target}՝", " → ".join(map(str, path)))
        print("Ուղու ընդհանուր կշիռը՝", dist[target])
    else:
        print(f"{start}-ից {target} ուղի չկա։")