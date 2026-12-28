
# FRONTIER-BASED INDOOR EXPLORATION
# Milestone 3: Simulated Drone Movement

grid = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, -1, -1, -1, 1],
    [1, 0, 0, -1, 1, -1, 1],
    [1, 0, 0, -1, -1, -1, 1],
    [1, 1, 1, 1, 1, 1, 1]
]

drone_position = (2, 2)


# Check whether a cell is a frontier
def is_frontier(row, col):

    if grid[row][col] != 0:
        return False

    neighbours = [
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1)
    ]

    return any(
        grid[r][c] == -1
        for r, c in neighbours
    )


# Detect frontier cells
def detect_frontiers():

    frontiers = []

    for row in range(1, len(grid) - 1):
        for col in range(1, len(grid[0]) - 1):

            if is_frontier(row, col):
                frontiers.append((row, col))

    return frontiers


# Group connected frontier cells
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


# Calculate distance
def calculate_distance(cell):

    r1, c1 = drone_position
    r2, c2 = cell

    return ((r2-r1)**2 + (c2-c1)**2)**0.5


# Select nearest frontier target
def select_target(clusters):

    candidates = [
        cell
        for cluster in clusters
        for cell in cluster
        if cell != drone_position
    ]

    if not candidates:
        return None

    return min(candidates, key=calculate_distance)


# Simulate drone movement
def move_drone(target):

    global drone_position

    if target is None:
        print("No available target.")
        return

    print("\nDrone starting position:", drone_position)
    print("Exploration target:", target)

    # Move one cell at a time along free cells
    row, col = drone_position
    target_row, target_col = target

    while row != target_row or col != target_col:

        if row != target_row:
            row += 1 if target_row > row else -1

        elif col != target_col:
            col += 1 if target_col > col else -1

        if grid[row][col] != 0:
            print("Movement blocked by an obstacle or unknown cell.")
            return

        drone_position = (row, col)
        print("Drone moved to:", drone_position)

    print("Target reached!")


# Main program
if __name__ == "__main__":

    frontiers = detect_frontiers()
    clusters = cluster_frontiers(frontiers)

    print("Detected frontiers:", frontiers)
    print("Frontier clusters:", clusters)

    target = select_target(clusters)

    move_drone(target)
