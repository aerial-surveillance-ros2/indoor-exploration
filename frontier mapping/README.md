# Indoor Drone Exploration – Week 2

## Overview
This project focuses on understanding and implementing basic indoor exploration techniques for an autonomous drone. The Week 2 work involved studying exploration algorithms and developing Python-based prototypes to understand how a drone can explore an unknown indoor environment.

## Work Completed

### 1. Frontier-Based Exploration
- Studied the concept of frontier-based exploration.
- Represented an indoor environment using a 2D occupancy grid.
- Used three cell states:
  - `0` – Free space
  - `1` – Obstacle
  - `-1` – Unknown space
- Implemented frontier detection by identifying free cells adjacent to unknown cells.

### 2. Frontier Clustering
- Implemented a clustering method to group connected frontier cells.
- Used a stack-based Depth-First Search (DFS) approach.
- Grouped neighbouring frontier cells into clusters.

### 3. Target Selection
- Implemented Euclidean distance calculation.
- Selected the nearest frontier as the next exploration target.

### 4. Movement Simulation
- Developed a basic grid-based movement simulation.
- Updated the drone's position as it moved towards the selected target.

### 5. Map Updating
- Implemented a basic map-updating mechanism.
- Updated neighbouring unknown cells during simulated exploration.

### 6. BFS Path Planning
- Studied Breadth-First Search (BFS).
- Implemented BFS to find a shortest path between a starting position and a target.
- Tested obstacle avoidance using a sample grid.
- Integrated BFS path planning into the exploration prototype.

### 7. Integrated Exploration
Combined the main components into an integrated Python prototype:

- Occupancy grid representation
- Frontier detection
- Frontier clustering
- Distance calculation
- Target selection
- BFS path planning
- Simulated drone movement
- Map updating
- Repeated exploration loop

### 8. Indoor Zone Tracking
Created a basic classroom zone-tracking prototype to represent exploration progress across predefined areas.

## Project Structure

```text
indoor_exploration/
│
├── frontier_exploration.py
├── frontier_clustering.py
├── exploration_movement.py
├── map_updating.py
├── room_tracking.py
├── bfs_path_planning.py
├── integrated_exploration.py
└── README.md
```

## Current Limitations

- The occupancy grid is manually defined in Python.
- Map updates use a simplified simulated observation model.
- Drone movement is represented through grid-coordinate changes.
- The Python prototype is not yet connected to Gazebo or ROS 2.
- No real drone sensors or physical flight behaviour are implemented.

## Next Steps

- Improve the simulated sensor and map-updating model.
- Connect the exploration algorithm to the Gazebo classroom environment.
- Integrate ROS 2 for communication between simulation and exploration nodes.
- Explore how the approach can be extended to multiple drones.

## Technologies and Concepts

- Python
- ROS 2 (future integration)
- Gazebo Sim (simulation environment)
- Occupancy Grid Mapping
- Frontier-Based Exploration
- Depth-First Search (DFS)
- Breadth-First Search (BFS)
- Grid-Based Path Planning

## Week 2 Outcome

Developed a foundational understanding of indoor exploration and implemented a Python prototype combining frontier-based exploration with BFS path planning. The work provides a starting point for future integration with the Gazebo classroom simulation and ROS 2.
