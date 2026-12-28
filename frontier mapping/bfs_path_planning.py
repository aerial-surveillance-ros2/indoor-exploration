
# BFS PATH PLANNING - OBSTACLE AVOIDANCE TEST

from collections import deque

# 0 = Free space
# 1 = Obstacle
# -1 = Unknown space

grid = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1]
]

start = (1, 1)
goal = (1, 5)


def is_valid(row, col):

    if 0 <= row < len(grid) and 0 <= col < len(grid[0]):
        return grid[row][col] == 0

    return False


def bfs(start, goal):

    queue = deque([start])

    visited = {start}

    parent = {start: None}

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue:

        current = queue.popleft()

        if current == goal:
            break

        row, col = current

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            neighbour = (new_row, new_col)

            if neighbour not in visited and is_valid(new_row, new_col):

                visited.add(neighbour)
                parent[neighbour] = current
                queue.append(neighbour)

    if goal not in parent:
        return None

    path = []
    current = goal

    while current is not None:

        path.append(current)
        current = parent[current]

    path.reverse()

    return path


if __name__ == "__main__":

    print("Grid:")

    for row in grid:
        print(row)

    print("\nStarting position:", start)
    print("Target position:", goal)

    path = bfs(start, goal)

    if path:

        print("\nAlternative path found!")
        print("Path:", path)
        print("Number of movements:", len(path) - 1)

    else:

        print("\nNo valid path found!")
