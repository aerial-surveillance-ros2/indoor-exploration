
# FRONTIER-BASED INDOOR EXPLORATION
# Milestone 2: Frontier Clustering

# Map representation:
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

# Initial drone position
drone_position = (2, 2)


# 1. Check whether a cell is a frontier
def is_frontier(row, col):

    if grid[row][col] != 0:
        return False

    neighbours = [
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1)
    ]

    for r, c in neighbours:

        if grid[r][c] == -1:
            return True

    return False


# 2. Detect frontier cells
def detect_frontiers():

    frontiers = []

    for row in range(1, len(grid) - 1):

        for col in range(1, len(grid[0]) - 1):

            if is_frontier(row, col):
                frontiers.append((row, col))

    return frontiers


# 3. Group connected frontier cells into clusters
def cluster_frontiers(frontiers):

    clusters = []
    remaining = set(frontiers)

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


# 4. Calculate distance from drone to a frontier
def calculate_distance(frontier):

    r1, c1 = drone_position
    r2, c2 = frontier

    return ((r2 - r1)**2 + (c2 - c1)**2)**0.5


# 5. Select the nearest frontier cluster
def select_frontier_cluster(clusters):

    valid_clusters = []

    for cluster in clusters:

        valid_cells = [
            cell for cell in cluster
            if cell != drone_position
        ]

        if valid_cells:
            valid_clusters.append(valid_cells)

    if not valid_clusters:
        return None

    selected_cluster = min(
        valid_clusters,
        key=lambda cluster: min(
            calculate_distance(cell) for cell in cluster
        )
    )

    target = min(
        selected_cluster,
        key=calculate_distance
    )

    return selected_cluster, target


# 6. Main program
if __name__ == "__main__":

    frontiers = detect_frontiers()

    print("\nDetected frontier cells:")
    print(frontiers)

    clusters = cluster_frontiers(frontiers)

    print("\nFrontier clusters:")
    for i, cluster in enumerate(clusters, start=1):
        print(f"Cluster {i}: {cluster}")

    result = select_frontier_cluster(clusters)

    if result:

        selected_cluster, target = result

        print("\nSelected cluster:")
        print(selected_cluster)

        print("\nNext exploration target:")
        print(target)

    else:
        print("\nNo available frontier targets.")

