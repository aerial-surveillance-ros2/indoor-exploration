from collections import deque
from dataclasses import dataclass, field


@dataclass
class Drone:
    name: str
    position: str
    explored_rooms: set = field(default_factory=set)
    detections: list = field(default_factory=list)
    available: bool = True


class IndoorExplorationSystem:

    def __init__(self, indoor_map, rooms, drone_positions):

        self.indoor_map = indoor_map
        self.unexplored_rooms = set(rooms)
        self.blocked_rooms = set()
        self.task_owner = {}
        self.detection_log = []

        self.drones = {
            name: Drone(name, position)
            for name, position in drone_positions.items()
        }

    # ROUTE PLANNING USING BREADTH-FIRST SEARCH

    def find_route(self, start, destination):

        if start not in self.indoor_map:
            return None

        if destination not in self.indoor_map:
            return None

        queue = deque([start])
        parent = {start: None}

        while queue:

            current = queue.popleft()

            if current == destination:

                route = []

                while current is not None:
                    route.append(current)
                    current = parent[current]

                return route[::-1]

            for neighbour in self.indoor_map[current]:

                if neighbour not in parent:

                    parent[neighbour] = current
                    queue.append(neighbour)

        return None

    # EXPLORATION TASK SELECTION

    def select_room(self, drone):

        possible_rooms = []

        for room in self.unexplored_rooms:

            if room in self.task_owner:
                continue

            if room in self.blocked_rooms:
                continue

            route = self.find_route(drone.position, room)

            if route is not None:

                possible_rooms.append(
                    (len(route), room)
                )

        if not possible_rooms:
            return None

        possible_rooms.sort()

        return possible_rooms[0][1]

    # OBSTACLE DETECTION PLACEHOLDER

    def detect_obstacles(self, drone, next_location):

        # Replace this function with actual RGB-D/depth
        # sensor processing after Gazebo integration.

        return True

    # TARGET DETECTION PLACEHOLDER

    def search_for_targets(self, drone, room):

        # Replace this function with the selected
        # computer vision or target detection model.

        return []

    # NAVIGATION AND ROOM EXPLORATION

    def explore_room(self, drone, room):

        route = self.find_route(drone.position, room)

        if route is None:

            print("No route available:", room)

            self.blocked_rooms.add(room)

            return False

        print("\n", drone.name, "route:", route)

        for next_location in route[1:]:

            path_clear = self.detect_obstacles(
                drone, next_location
            )

            if not path_clear:

                print("Obstacle detected.")
                print("Stopping and reassessing route.")

                self.blocked_rooms.add(room)

                return False

            drone.position = next_location

            print(
                drone.name,
                "reached",
                next_location
            )

        print(drone.name, "searching", room)

        detections = self.search_for_targets(
            drone, room
        )

        for detection in detections:

            record = {
                "drone": drone.name,
                "room": room,
                "detection": detection
            }

            drone.detections.append(record)
            self.detection_log.append(record)

            print("Candidate target:", record)

        drone.explored_rooms.add(room)

        self.unexplored_rooms.discard(room)

        self.task_owner.pop(room, None)

        print(room, "marked as EXPLORED")

        return True

    # MAIN MISSION EXECUTION

    def run(self):

        print("GAMMA 2 INDOOR EXPLORATION SYSTEM")

        while self.unexplored_rooms:

            progress = False

            for drone in self.drones.values():

                if not drone.available:
                    continue

                room = self.select_room(drone)

                if room is None:
                    continue

                self.task_owner[room] = drone.name

                print(
                    "\nTask assigned:",
                    drone.name,
                    "->",
                    room
                )

                completed = self.explore_room(
                    drone, room
                )

                if completed:
                    progress = True

            if not progress:
                print("No further reachable tasks.")
                break

        self.generate_report()

    # FINAL MISSION REPORT

    def generate_report(self):

        print("\n========== MISSION REPORT ==========")

        for drone in self.drones.values():

            print(
                drone.name,
                "explored:",
                sorted(drone.explored_rooms)
            )

        print(
            "Unexplored rooms:",
            sorted(self.unexplored_rooms)
        )

        print(
            "Blocked rooms:",
            sorted(self.blocked_rooms)
        )

        print(
            "Candidate detections:",
            len(self.detection_log)
        )

        print("====================================")


def main():

    indoor_map = {

        "START": ["CORRIDOR_A", "CORRIDOR_B"],

        "CORRIDOR_A": [
            "START",
            "ROOM_1",
            "ROOM_2"
        ],

        "CORRIDOR_B": [
            "START",
            "ROOM_3"
        ],

        "ROOM_1": ["CORRIDOR_A"],

        "ROOM_2": ["CORRIDOR_A"],

        "ROOM_3": ["CORRIDOR_B"]
    }

    rooms = {
        "ROOM_1",
        "ROOM_2",
        "ROOM_3"
    }

    drone_positions = {

        "DRONE_1": "START",

        "DRONE_2": "START"
    }

    system = IndoorExplorationSystem(
        indoor_map,
        rooms,
        drone_positions
    )

    system.run()


if __name__ == "__main__":

    main()
