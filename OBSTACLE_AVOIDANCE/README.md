# Obstacle Avoidance

Part of the **DROWN SWARM – Indoor Exploration and Search System**

## 1. Overview

This module focuses on identifying obstacles in an indoor environment and developing basic obstacle-handling logic to support safe drone navigation.

## 2. Assigned Responsibility

- Identify obstacles in the sample indoor environment.
- Study obstacle detection and handling approaches.
- Develop an initial obstacle-detection prototype.
- Explore safe movement decisions based on obstacle distance and available clearance.

## 3. Work Completed

### Environment Inspection
- Opened and inspected the existing classroom environment in Gazebo.
- Identified walls, tables, chairs and benches.
- Documented navigation concerns associated with furniture, narrow gaps and overhead clearance.

### Obstacle Handling Approach
Developed an initial reactive approach:

1. Check the distance to nearby obstacles.
2. Stop if the forward path is blocked.
3. Evaluate alternative directions.
4. Consider available clearance before choosing a direction.
5. Stop and reassess if no safe direction is available.

### Python Prototype
Created an initial Python prototype using sample sensor readings to demonstrate basic obstacle-handling decisions.

## 4. Experiments and Testing

The prototype was tested with different sample input conditions:

- Forward path clear.
- Preferred direction available.
- Preferred direction blocked with another alternative available.
- Multiple alternative directions available.
- No safe direction available.

The prototype demonstrated basic movement decisions using these sample inputs.

**Note:** These experiments use manually assigned sample values, not actual sensor measurements.

## 5. Files in This Module

| File | Description |
|---|---|
| `obstacle_detection.py` | Initial Python obstacle-detection and avoidance decision prototype. |
| `obstacle_list.md` | Inventory of identified classroom obstacles and navigation considerations. |

## 6. Current Limitations

- Actual sensor data is not yet integrated.
- The prototype is not connected to the Gazebo drone.
- Obstacle dimensions and safe-clearance values are provisional.
- Dynamic obstacle detection and real-time navigation have not been implemented.
- The prototype has not been validated through actual drone simulation.

## 7. Future Work

- Finalize the obstacle-detection sensor approach in coordination with the team.
- Integrate sensor data into the detection logic.
- Test obstacle handling in the Gazebo environment.
- Coordinate with the navigation module for route selection.
- Validate the approach through simulation experiments.

## 8. Current Status

The initial obstacle inventory, handling approach and sample-data Python prototype have been completed.

Sensor integration, simulation testing and system-level validation remain pending.
