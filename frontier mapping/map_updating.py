
# FRONTIER-BASED INDOOR EXPLORATION
# Milestone 4: Map Updating

# 0 = Free
# 1 = Obstacle
# -1 = Unknown

grid = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, -1, -1, -1, 1],
    [1, 0, 0, -1, 1, -1, 1],
    [1, 0, 0, -1, -1, -1, 1],
    [1, 1, 1, 1, 1, 1, 1]
]

drone_position = (2, 2)


# Display the map
def display_map():

    symbols = {
        0: "F",
        1: "#",
        -1: "?"
    }

    for row in grid:
        print(" ".join(symbols[cell] for cell in row))


# Detect frontier cells
def detect_frontiers():

    frontiers = []

    for row in range(1, len(grid) - 1):
        for col in range(1, len(grid[0]) - 1):

            if grid[row][col] != 0:
                continue

            neighbours = [
                (row - 1, col),
                (row + 1, col),
                (row, col - 1),
                (row, col + 1)
            ]

            if any(grid[r][c] == -1 for r, c in neighbours):
                frontiers.append((row, col))

    return frontiers


# Select nearest frontier
def select_target(frontiers):

    valid = [
        cell for cell in frontiers
        if cell != drone_position
    ]

    if not valid:
        return None

    return min(
        valid,
        key=lambda cell:
        (cell[0] - drone_position[0])**2
        + (cell[1] - drone_position[1])**2
    )


# Simulate exploration and map updating
def update_map():

    row, col = drone_position

    # Simulated sensor observations:
    # Unknown neighbouring cells are now observed.
    neighbours = [
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1)
    ]

    for r, c in neighbours:

        if grid[r][c] == -1:
            grid[r][c] = 0

    print("\nMap updated!")


# Main program
if __name__ == "__main__":

    print("Initial map:")
    display_map()

    frontiers = detect_frontiers()

    target = select_target(frontiers)

    print("\nSelected frontier:", target)

    if target is not None:

        drone_position = target

        print("Drone moved to:", drone_position)

        update_map()

        print("\nUpdated map:")
        display_map()

        print("\nNew frontiers:", detect_frontiers())

