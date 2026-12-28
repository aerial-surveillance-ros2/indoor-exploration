
# FRONTIER-BASED INDOOR EXPLORATION
# Milestone 5: Classroom Zone Tracking

# Divide one classroom into three zones

zones = {
    "Zone 1": "Unexplored",
    "Zone 2": "Unexplored",
    "Zone 3": "Unexplored"
}

# Simulated drone positions and their corresponding zones
exploration_path = [
    "Zone 1",
    "Zone 2",
    "Zone 3"
]


# Display zone status
def display_status():

    print("\nClassroom Exploration Status:")

    for zone, status in zones.items():
        print(zone, ":", status)


# Update zone status
def update_zone(current_zone):

    # Mark previously explored zones as explored
    for zone in zones:

        if zones[zone] == "Exploring":
            zones[zone] = "Explored"

    # Mark the current zone as being explored
    zones[current_zone] = "Exploring"


# Main program
if __name__ == "__main__":

    print("Starting classroom exploration...")

    display_status()

    for current_zone in exploration_path:

        print("\nDrone entered:", current_zone)

        update_zone(current_zone)

        display_status()

    # Mark the final zone as explored
    for zone in zones:

        if zones[zone] == "Exploring":
            zones[zone] = "Explored"

    print("\nExploration completed!")

    display_status()
