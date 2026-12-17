from collections import deque
from math import inf

def bellman_ford(vertices, edges, start):
    dist = dict.fromkeys(vertices, inf)
    prev = dict.fromkeys(dist)
    dist[start] = 0
    for _ in range(len(dist) - 1):
        changed = False
        for source, target, weight in edges:
            if dist[source] == inf:
                continue

            new_dist = dist[source] + weight
            if new_dist < dist[target]:
                dist[target] = new_dist
                prev[target] = source
                changed = True

        if not changed:
            return dist, prev

    neighbors = {node: [] for node in dist}
    affected = set()
    for source, target, weight in edges:
        neighbors[source].append(target)
        if dist[source] != inf and dist[source] + weight < dist[target]:
            affected.add(target)

    queue = deque(affected)
    while queue:
        node = queue.popleft()
        dist[node] = -inf
        prev[node] = None
        for neighbor in neighbors[node]:
            if neighbor not in affected:
                affected.add(neighbor)
                queue.append(neighbor)

    return dist, prev

def restore_path(dist, prev, target):
    if dist[target] in (inf, -inf):
        return []

    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path

if __name__ == "__main__":
    vertices = "ABCDEFGH"
    edges = [
        ("G", "H", 2),
        ("F", "H", 1),
        ("E", "H", 9),
        ("D", "F", 5),
        ("D", "G", 2),
        ("D", "E", -4),
        ("C", "D", 8),
        ("C", "G", 11),
        ("B", "E", 11),
        ("B", "D", 4),
        ("B", "C", 4),
        ("A", "B", 3),
        ("A", "C", 6),
    ]

    dist, prev = bellman_ford(vertices, edges, "A")
    print("Ամենակարճ հեռավորությունները A-ից՝", dist)
    print("Ամենակարճ ուղին դեպի E՝", " → ".join(restore_path(dist, prev, "E")))

    cycle_edges = [
        ("S", "A", 1),
        ("A", "B", 1),
        ("B", "A", -3),
        ("B", "T", 2),
        ("S", "U", 4),
    ]
    cycle_dist, _ = bellman_ford("SABTU", cycle_edges, "S")
    print("Բացասական ցիկլով օրինակի հեռավորությունները՝", cycle_dist)