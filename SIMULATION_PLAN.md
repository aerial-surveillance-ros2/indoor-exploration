# Indoor Simulation Development Plan

## 1. Objective

The objective is to establish a simulated indoor environment in which two drones can explore rooms and corridors, navigate around obstacles and search for possible trapped civilians.

## 2. Simulation Environment

The proposed simulation will use:

- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Gazebo Harmonic
- PX4 Autopilot
- Python 3

## 3. Environment Design

The initial simulation will contain:

- Multiple rooms connected by corridors.
- Walls, doors and entrances.
- Obstacles placed at selected locations.
- Possible target locations.
- Suitable starting positions for the drones.

The initial environment will use a single-floor layout to simplify development and testing.

## 4. Development Stages

### Stage 1: Simulation Setup
- Verify ROS 2 and Gazebo installations.
- Configure the required simulation environment.
- Explore PX4 Software-in-the-Loop (SITL) integration.

### Stage 2: Indoor Environment Creation
- Design the indoor floor layout.
- Create the corresponding Gazebo world.
- Verify the environment and room connectivity.

### Stage 3: Drone Integration
- Spawn a simulated drone.
- Test basic movement and position control.
- Explore communication through ROS 2.

### Stage 4: Individual Module Development
- Develop exploration logic.
- Develop navigation and route planning.
- Investigate obstacle detection and avoidance.
- Develop target detection and search.

### Stage 5: Multi-Drone Integration
- Introduce the second drone.
- Explore area allocation and coordination.
- Investigate information sharing between drones.

### Stage 6: Testing
- Test movement between rooms.
- Test obstacle-handling scenarios.
- Test target detection.
- Evaluate exploration and coordination.

## 5. Expected Results

- A simulated indoor environment.
- Drone models operating inside the environment.
- Initial exploration and navigation functionality.
- Obstacle-handling and target-search prototypes.
- Initial multi-drone coordination experiments.

## 6. Current Status

This document describes the planned simulation development process. The stages will be updated as implementation and testing progress.

## 7. Future Scope

- More complex indoor environments.
- Improved autonomous exploration.
- Efficient multi-drone coordination.
- Real-time mapping and information sharing.
- Improved target localization and rescue route planning.
