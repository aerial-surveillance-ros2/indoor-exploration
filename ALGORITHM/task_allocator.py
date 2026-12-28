
from collections import deque


class TaskAllocator:
    """
    Allocates indoor exploration tasks between two drones.
    """

    def __init__(self, environment):
        self.environment = environment

        self.drones = {
            "Drone 1": {
                "position": "Entrance",
                "available": True,
                "task": None
            },
            "Drone 2": {
                "position": "Entrance",
                "available": True,
                "task": None
            }
        }

        self.unexplored_rooms = set(environment)
        self.completed_rooms = set()
        self.assignments = {}

    def shortest_distance(self, start, destination):
        """Calculate shortest distance using BFS."""

        queue = deque([(start, 0)])
        visited = {start}

        while queue:
            current, distance = queue.popleft()

            if current == destination:
                return distance

            for neighbor in self.environment.get(current, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, distance + 1))

        return float("inf")

    def allocate_tasks(self):
        """Assign the nearest available unexplored room."""

        for drone_name, drone in self.drones.items():

            if not drone["available"] or drone["task"] is not None:
                continue

            reachable_rooms = [
                room for room in self.unexplored_rooms
                if room not in self.assignments
                and self.shortest_distance(
                    drone["position"], room
                ) != float("inf")
            ]

            if not reachable_rooms:
                continue

            destination = min(
                reachable_rooms,
                key=lambda room: self.shortest_distance(
                    drone["position"], room
                )
            )

            drone["task"] = destination
            self.assignments[destination] = drone_name

            print(f"{drone_name} assigned to {destination}")

    def complete_task(self, drone_name):
        """Mark the assigned room as explored."""

        drone = self.drones[drone_name]
        room = drone["task"]

        if room is None:
            print(f"{drone_name} has no assigned task.")
            return

        drone["position"] = room
        self.completed_rooms.add(room)
        self.unexplored_rooms.discard(room)
        self.assignments.pop(room, None)
        drone["task"] = None

        print(f"{drone_name} completed exploration of {room}")

    def set_drone_availability(self, drone_name, available):
        """Update drone availability and release unfinished tasks."""

        drone = self.drones[drone_name]
        drone["available"] = available

        if not available and drone["task"] is not None:
            room = drone["task"]
            self.assignments.pop(room, None)
            drone["task"] = None

            print(f"{room} released for reassignment.")

    def display_status(self):
        """Display the current exploration status."""

        print("\n========== EXPLORATION STATUS ==========")

        for name, drone in self.drones.items():
            print(f"\n{name}")
            print(f"Position : {drone['position']}")
            print(f"Available: {drone['available']}")
            print(f"Task     : {drone['task']}")

        print("\nCompleted rooms:", sorted(self.completed_rooms))
        print("Unexplored rooms:", sorted(self.unexplored_rooms))
        print("========================================")


if __name__ == "__main__":

    indoor_environment = {
        "Entrance": ["Room A", "Room B"],
        "Room A": ["Entrance", "Room C"],
        "Room B": ["Entrance", "Room D"],
        "Room C": ["Room A", "Room E"],
        "Room D": ["Room B", "Room E"],
        "Room E": ["Room C", "Room D"]
    }

    allocator = TaskAllocator(indoor_environment)

    print("\nTWO-DRONE TASK ALLOCATION SYSTEM")
    print("--------------------------------")

    allocator.allocate_tasks()
    allocator.display_status()

    allocator.complete_task("Drone 1")
    allocator.complete_task("Drone 2")

    allocator.allocate_tasks()
    allocator.display_status()
