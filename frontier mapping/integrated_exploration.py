
# INTEGRATED FRONTIER-BASED INDOOR EXPLORATION
# With BFS Path Planning

import math
from collections import deque

# 0 = Free space
# 1 = Obstacle
# -1 = Unknown space

grid = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, -1, -1, -1, 1],
    [1, 0, 0, -1, 1, -1, 1],
    [1, 0, 0, -1, -1, -1, 1],
    [1, 1, 1, 1, 1, 1, 1]
]

drone_position = (2, 2)


def display_map():
    print("\nCurrent Map:")
    for row in grid:
        print(row)


# FRONTIER DETECTION

def is_frontier(row, col):

    if grid[row][col] != 0:
        return False

    neighbours = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ]

    for dr, dc in neighbours:
        nr, nc = row + dr, col + dc

        if (0 <= nr < len(grid) and
                0 <= nc < len(grid[0])):

            if grid[nr][nc] == -1:
                return True

    return False


def detect_frontiers():

    frontiers = []

    for row in range(len(grid)):
        for col in range(len(grid[0])):

            if is_frontier(row, col):
                frontiers.append((row, col))

    return frontiers


# FRONTIER CLUSTERING

def cluster_frontiers(frontiers):

    remaining = set(frontiers)
    clusters = []

    while remaining:

        start = remaining.pop()
        cluster = [start]
        stack = [start]

        while stack:

            row, col = stack.pop()

            neighbours = [
                (row - 1, col),
                (row + 1, col),
                (row, col - 1),
                (row, col + 1)
            ]

            for neighbour in neighbours:

                if neighbour in remaining:
                    remaining.remove(neighbour)
                    cluster.append(neighbour)
                    stack.append(neighbour)

        clusters.append(cluster)

    return clusters


# DISTANCE CALCULATION

def calculate_distance(a, b):

    return math.sqrt(
        (b[0] - a[0]) ** 2 +
        (b[1] - a[1]) ** 2
    )


# TARGET SELECTION

def select_target(clusters):

    best_target = None
    shortest_distance = float("inf")

    for cluster in clusters:

        for frontier in cluster:

            if frontier == drone_position:
                continue

            distance = calculate_distance(
                drone_position, frontier
            )

            if distance < shortest_distance:
                shortest_distance = distance
                best_target = frontier

    return best_target


# BFS PATH PLANNING

def bfs(start, goal):

    queue = deque([start])
    visited = {start}
    parent = {start: None}

    directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ]

    while queue:

        current = queue.popleft()

        if current == goal:
            break

        row, col = current

        for dr, dc in directions:

            nr, nc = row + dr, col + dc
            neighbour = (nr, nc)

            if (0 <= nr < len(grid) and
                    0 <= nc < len(grid[0]) and
                    grid[nr][nc] == 0 and
                    neighbour not in visited):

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


# DRONE MOVEMENT

def move_drone(path):

    global drone_position

    if not path:
        return False

    print("\nFollowing BFS path:")

    for position in path[1:]:

        drone_position = position
        print("Drone position:", drone_position)

    print("Target reached:", drone_position)

    return True


# SIMULATED MAP UPDATING

def update_map():

    row, col = drone_position

    neighbours = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ]

    for dr, dc in neighbours:

        nr, nc = row + dr, col + dc

        if (0 <= nr < len(grid) and
                0 <= nc < len(grid[0])):

            if grid[nr][nc] == -1:

                # Simplified simulated observation:
                # Treat unknown neighbouring cells as free.
                grid[nr][nc] = 0

    print("\nMap updated.")
    display_map()


# CONTINUOUS EXPLORATION

def explore():

    iteration = 1

    print("\nSTARTING EXPLORATION")

    while True:

        print("\n========== ITERATION", iteration, "==========")

        frontiers = detect_frontiers()

        print("Detected frontiers:", frontiers)

        if not frontiers:
            print("No frontiers remaining.")
            break

        clusters = cluster_frontiers(frontiers)

        print("Frontier clusters:", clusters)

        target = select_target(clusters)

        if target is None:
            print("No new target available.")
            break

        print("Selected target:", target)

        path = bfs(drone_position, target)

        if path is None:
            print("No reachable path to target.")
            break

        print("BFS path:", path)

        if not move_drone(path):
            print("Movement failed.")
            break

        update_map()

        iteration += 1

    print("\nEXPLORATION COMPLETED")
    print("Final drone position:", drone_position)


# MAIN PROGRAM

if __name__ == "__main__":

    print("INITIAL OCCUPANCY GRID")
    display_map()

    print("\nInitial drone position:", drone_position)

    explore()
