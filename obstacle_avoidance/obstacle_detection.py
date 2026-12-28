# Sample sensor readings (in cm)
front_distance = 80
left_distance = 120
right_distance = 180
above_distance = 40

# Minimum safe distance
safe_distance = 100
drone_width = 30  # Provisional overall width in cm
extra_clearance = 10  # Additional clearance in cm
minimum_gap = drone_width + extra_clearance
drone_height = 15  # Provisional height in cm
extra_vertical_clearance = 10  # Additional vertical clearance
minimum_vertical_space = drone_height + extra_vertical_clearance
left_gap = 50
right_gap = 50
if front_distance >= safe_distance:
    print("Path clear. Move forward.")

else:
    safe_options = {}

    if left_distance >= safe_distance and left_gap >= minimum_gap:
        safe_options["left"] = left_distance
    if right_distance >= safe_distance and right_gap >= minimum_gap:
        safe_options["right"] = right_distance

    if above_distance >= minimum_vertical_space:
        safe_options["upward"] = above_distance

    preferred_direction = "right"

    if preferred_direction in safe_options:
        print("Preferred direction is safe. Move", preferred_direction)

    elif safe_options:
        print("Preferred direction blocked. Available alternatives:")

        for direction, distance in safe_options.items():
            print(direction, "- sample distance/space reading:", distance, "cm")

    else:
        print("No safe direction. Stop and reassess.")
