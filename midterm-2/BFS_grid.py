from collections import deque

DIRECTIONS = ((0, 1), (1, 0), (0, -1), (-1, 0))

def shortest_exit(grid):
    rows = len(grid)
    cols = len(grid[0])

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "S":
                start = (row, col)

    queue = deque([start])
    distance = [[-1] * cols for _ in range(rows)]
    previous = [[None] * cols for _ in range(rows)]
    start_row, start_col = start
    distance[start_row][start_col] = 0

    while queue:
        row, col = queue.popleft()
        if grid[row][col] == "E":
            path = [(row, col)]
            while path[-1] != start:
                path_row, path_col = path[-1]
                path.append(previous[path_row][path_col])
            path.reverse()
            return distance[row][col], path
        for dr, dc in DIRECTIONS:
            next_row, next_col = row + dr, col + dc
            if not (0 <= next_row < rows and 0 <= next_col < cols):
                continue
            if grid[next_row][next_col] == "#" or distance[next_row][next_col] != -1:
                continue
            distance[next_row][next_col] = distance[row][col] + 1
            previous[next_row][next_col] = (row, col)
            queue.append((next_row, next_col))

    return -1, []

if __name__ == "__main__":
    grid = [
        "S..#...",
        ".#...#.",
        ".#.....",
        "..##...",
        "#.#E.#.",
    ]

    steps, path = shortest_exit(grid)
    if steps == -1:
        print("Ելքն անհասանելի է։")
    else:
        print("Ելքին հասնելու նվազագույն քայլերի քանակը՝", steps)
        print("Ամենակարճ ուղին՝", " → ".join(str(cell) for cell in path))