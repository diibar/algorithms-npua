from math import inf

def floyd_warshall(node_count, edges):
    dist = [[inf] * node_count for _ in range(node_count)]
    for node in range(node_count):
        dist[node][node] = 0

    for source, target, weight in edges:
        dist[source][target] = min(dist[source][target], weight)

    for middle in range(node_count):
        for source in range(node_count):
            for target in range(node_count):
                through_middle = dist[source][middle] + dist[middle][target]
                if through_middle < dist[source][target]:
                    dist[source][target] = through_middle

    cycle_nodes = [node for node in range(node_count) if dist[node][node] < 0]
    for middle in cycle_nodes:
        for source in range(node_count):
            if dist[source][middle] == inf:
                continue
            for target in range(node_count):
                if dist[middle][target] != inf:
                    dist[source][target] = -inf
    return dist

def print_distances(labels, dist):
    print("   " + "".join(f"{label:>5}" for label in labels))
    for label, row in zip(labels, dist):
        values = ["∞" if value == inf else "-∞" if value == -inf else str(value)
                  for value in row]
        print(f"{label:>3}" + "".join(f"{value:>5}" for value in values))

if __name__ == "__main__":
    labels = "ABCDEFGH"
    edges = [
        (0, 1, 3), (0, 2, 6),
        (1, 4, 11), (1, 3, 4), (1, 2, 4),
        (2, 3, 8), (2, 6, 11),
        (3, 5, 5), (3, 6, 2), (3, 4, -4),
        (6, 7, 2), (4, 7, 9), (5, 7, 1),
    ]
    print("Դասի գրաֆի հեռավորությունները՝")
    print_distances(labels, floyd_warshall(len(labels), edges))
    cycle_edges = [(0, 1, 1), (1, 2, 1), (2, 1, -3), (2, 3, 2)]
    print("\nԲացասական ցիկլով գրաֆի հեռավորությունները՝")
    print_distances("SABT", floyd_warshall(4, cycle_edges))