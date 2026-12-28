
# Frontier-Based Indoor Exploration
# Initial algorithm prototype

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

# Initial drone position (row, column)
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

    for r, c in neighbours:
        if grid[r][c] == -1:
            return True

    return False


# Detect all frontier cells
def detect_frontiers():

    frontiers = []

    for row in range(1, len(grid) - 1):
        for col in range(1, len(grid[0]) - 1):

            if is_frontier(row, col):
                frontiers.append((row, col))

    return frontiers


# Calculate distance from drone to frontier
def calculate_distance(frontier):

    r1, c1 = drone_position
    r2, c2 = frontier

    distance = ((r2 - r1)**2 + (c2 - c1)**2)**0.5

    return distance


# Select the nearest frontier
def select_frontier(frontiers):

    valid_frontiers = [
        frontier for frontier in frontiers
        if frontier != drone_position
    ]

    if not valid_frontiers:
        return None

    return min(valid_frontiers, key=calculate_distance)


# Main program
if __name__ == "__main__":

    frontiers = detect_frontiers()

    print("Detected frontiers:", frontiers)

    target = select_frontier(frontiers)

    print("Selected exploration target:", target)
