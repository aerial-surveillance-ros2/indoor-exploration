
# ==========================================================
# INTEGRATED FRONTIER-BASED INDOOR EXPLORATION
# BFS PATH PLANNING + GRAPHICAL VISUALIZATION + TESTING
# ==========================================================

import math
from collections import deque

import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch


# ----------------------------------------------------------
# 1. INITIAL ENVIRONMENT
# ----------------------------------------------------------

#  0 = Free space
#  1 = Obstacle
# -1 = Unknown space

grid = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, -1, -1, -1, 1],
    [1, 0, 0, -1, 1, -1, 1],
    [1, 0, 0, -1, -1, -1, 1],
    [1, 1, 1, 1, 1, 1, 1]
]

drone_position = (2, 2)

total_movements = 0
total_targets_reached = 0
total_path_length = 0


# ----------------------------------------------------------
# 2. GRAPHICAL VISUALIZATION
# ----------------------------------------------------------

plt.ion()

fig, ax = plt.subplots(figsize=(10, 7))


def visualize_map(frontiers=None, path=None):

    ax.clear()

    cmap = ListedColormap([
        'grey',
        'white',
        'black'
    ])

    norm = BoundaryNorm(
        [-1.5, -0.5, 0.5, 1.5],
        cmap.N
    )

    ax.imshow(
        grid,
        cmap=cmap,
        norm=norm,
        interpolation='nearest'
    )

    ax.set_xticks(range(len(grid[0])))
    ax.set_yticks(range(len(grid)))

    ax.set_xticks(
        [x - 0.5 for x in range(len(grid[0]) + 1)],
        minor=True
    )

    ax.set_yticks(
        [y - 0.5 for y in range(len(grid) + 1)],
        minor=True
    )

    ax.grid(
        which='minor',
        color='lightgrey',
        linewidth=1.5
    )

    ax.tick_params(
        which='minor',
        bottom=False,
        left=False
    )

    # Display frontiers
    if frontiers:

        rows = [p[0] for p in frontiers]
        cols = [p[1] for p in frontiers]

        ax.scatter(
            cols,
            rows,
            color='yellow',
            edgecolors='orange',
            s=130,
            label='Frontiers',
            zorder=3
        )

    # Display planned BFS path
    if path:

        rows = [p[0] for p in path]
        cols = [p[1] for p in path]

        ax.plot(
            cols,
            rows,
            color='blue',
            linewidth=3,
            marker='o',
            markersize=5,
            label='BFS Path',
            zorder=4
        )

    # Display drone
    ax.scatter(
        drone_position[1],
        drone_position[0],
        color='red',
        edgecolors='darkred',
        s=220,
        marker='o',
        label='Drone',
        zorder=5
    )

    ax.set_title(
        f"Autonomous Indoor Exploration\n"
        f"Drone Position: {drone_position}",
        fontsize=14
    )

    ax.set_xlabel("Grid Column")
    ax.set_ylabel("Grid Row")

    legend_elements = [
        Patch(facecolor='black', label='Obstacle'),
        Patch(facecolor='white', edgecolor='grey',
              label='Free Space'),
        Patch(facecolor='grey', label='Unknown Space'),
        Patch(facecolor='yellow', label='Frontier')
    ]

    ax.legend(
        handles=legend_elements,
        loc='upper left',
        bbox_to_anchor=(1.02, 1)
    )

    ax.set_aspect('equal')

    fig.tight_layout()

    fig.canvas.draw_idle()
    plt.pause(0.6)


# ----------------------------------------------------------
# 3. DISPLAY MAP IN TERMINAL
# ----------------------------------------------------------

def display_map():

    print("\nCurrent Occupancy Grid:")

    for row in grid:
        print(row)


# ----------------------------------------------------------
# 4. FRONTIER DETECTION
# ----------------------------------------------------------

def is_frontier(row, col):

    if grid[row][col] != 0:
        return False

    neighbours = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in neighbours:

        nr = row + dr
        nc = col + dc

        if (
            0 <= nr < len(grid)
            and 0 <= nc < len(grid[0])
        ):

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


# ----------------------------------------------------------
# 5. FRONTIER CLUSTERING
# ----------------------------------------------------------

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


# ----------------------------------------------------------
# 6. DISTANCE CALCULATION
# ----------------------------------------------------------

def calculate_distance(a, b):

    return math.sqrt(
        (b[0] - a[0]) ** 2 +
        (b[1] - a[1]) ** 2
    )


# ----------------------------------------------------------
# 7. FRONTIER TARGET SELECTION
# ----------------------------------------------------------

def select_target(clusters):

    best_target = None
    shortest_distance = float("inf")

    print("\nEvaluating frontier targets:")

    for cluster_number, cluster in enumerate(clusters):

        print(f"\nCluster {cluster_number + 1}: {cluster}")

        for frontier in cluster:

            distance = calculate_distance(
                drone_position,
                frontier
            )

            print(
                f"Frontier {frontier} "
                f"Distance: {distance:.2f}"
            )

            if distance < shortest_distance:

                shortest_distance = distance
                best_target = frontier

    print("\nSelected nearest frontier:", best_target)

    return best_target


# ----------------------------------------------------------
# 8. BFS PATH PLANNING
# ----------------------------------------------------------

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

            nr = row + dr
            nc = col + dc

            neighbour = (nr, nc)

            if (
                0 <= nr < len(grid)
                and 0 <= nc < len(grid[0])
                and grid[nr][nc] == 0
                and neighbour not in visited
            ):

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


# ----------------------------------------------------------
# 9. DRONE MOVEMENT
# ----------------------------------------------------------

def move_drone(path, frontiers=None):

    global drone_position
    global total_movements
    global total_targets_reached
    global total_path_length

    if not path:
        return False

    print("\nFollowing BFS path:")

    for position in path[1:]:

        drone_position = position

        total_movements += 1

        print("Drone position:", drone_position)

        visualize_map(frontiers, path)

    total_targets_reached += 1
    total_path_length += len(path) - 1

    print("Target reached:", drone_position)

    return True


# ----------------------------------------------------------
# 10. SIMULATED MAP UPDATING
# ----------------------------------------------------------

def update_map():

    row, col = drone_position

    neighbours = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in neighbours:

        nr = row + dr
        nc = col + dc

        if (
            0 <= nr < len(grid)
            and 0 <= nc < len(grid[0])
        ):

            if grid[nr][nc] == -1:

                # Simplified simulated observation.
                # Unknown cells are assumed to be free.

                grid[nr][nc] = 0

    print("\nMap updated.")

    display_map()


# ----------------------------------------------------------
# 11. CONTINUOUS EXPLORATION
# ----------------------------------------------------------

def explore():

    iteration = 1

    print("\nSTARTING EXPLORATION")

    while True:

        print(
            "\n========== ITERATION",
            iteration,
            "=========="
        )

        frontiers = detect_frontiers()

        print("Detected frontiers:", frontiers)

        if not frontiers:

            print("No frontiers remaining.")
            break

        clusters = cluster_frontiers(frontiers)

        print("\nFrontier clusters:", clusters)

        target = select_target(clusters)

        if target is None:

            print("No new target available.")
            break

        print("\nSelected target:", target)

        path = bfs(drone_position, target)

        if path is None:

            print("No reachable path to target.")
            break

        print("BFS path:", path)

        visualize_map(frontiers, path)

        if not move_drone(path, frontiers):

            print("Movement failed.")
            break

        update_map()

        visualize_map(detect_frontiers())

        iteration += 1

    print("\nEXPLORATION COMPLETED")

    print("Final drone position:", drone_position)


# ----------------------------------------------------------
# 12. FINAL EXPLORATION STATISTICS
# ----------------------------------------------------------

def display_statistics():

    unknown_cells = sum(
        row.count(-1) for row in grid
    )

    total_cells = len(grid) * len(grid[0])

    known_cells = total_cells - unknown_cells

    exploration_percentage = (
        known_cells / total_cells
    ) * 100

    print("\n================================")
    print("       EXPLORATION REPORT")
    print("================================")

    print("Total drone movements:", total_movements)

    print("Frontier targets reached:", total_targets_reached)

    print("Total BFS path length:", total_path_length)

    print("Known cells:", known_cells)

    print("Unknown cells:", unknown_cells)

    print(
        f"Map coverage: {exploration_percentage:.2f}%"
    )

    print("================================")


# ----------------------------------------------------------
# 13. MAIN PROGRAM
# ----------------------------------------------------------

if __name__ == "__main__":

    print("INITIAL OCCUPANCY GRID")

    display_map()

    print("\nInitial drone position:", drone_position)

    visualize_map(detect_frontiers())

    explore()

    display_statistics()

    print("\nClose the graphical window to exit.")

    plt.ioff()
    plt.show()
