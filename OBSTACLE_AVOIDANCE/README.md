# Obstacle Detection and Avoidance

Part of the **DROWN SWARM – Indoor Exploration and Search System**

## 1. Overview

This module focuses on identifying obstacles in the indoor classroom environment and developing an obstacle-detection and avoidance approach to support safe drone navigation.

The implementation includes environment inspection, obstacle inventory preparation, Python-based obstacle evaluation, Gazebo LiDAR configuration and live sensor-data processing using ROS 2.

## 2. Assigned Responsibilities

- Study obstacle identification in the sample indoor environment.
- Prepare an obstacle list for the indoor environment.
- Develop an obstacle avoidance approach based on the identified environment.

## 3. Work Completed

### Environment Inspection

- Inspected the sample classroom environment in Gazebo.
- Identified walls, tables, chairs and benches.
- Analysed furniture placement and possible navigation constraints.
- Documented narrow gaps, wall clearance and overhead clearance considerations.
- Prepared `obstacle_list.md` containing the identified obstacles and navigation considerations.

### Obstacle Handling Approach

Developed a basic reactive obstacle-handling approach:

1. Check the distance to nearby obstacles.
2. Stop if the forward path is blocked.
3. Evaluate alternative directions.
4. Compare available clearance.
5. Recommend a suitable direction based on distance measurements.
6. Stop and reassess if no suitable direction is available.

### Python Prototype

Created `obstacle_detection.py` using sample sensor readings to demonstrate basic obstacle-handling decisions.

The prototype evaluates obstacle distances, checks available directions and generates preliminary movement recommendations using a configurable safety threshold.

### LiDAR and ROS 2 Integration

- Configured a GPU LiDAR sensor in the Gazebo test environment.
- Added a test drone to the classroom simulation.
- Verified LiDAR scan publication through the `/lidar` topic.
- Established communication between Gazebo and ROS 2 using `ros_gz_bridge`.
- Developed `lidar_obstacle_node.py` to subscribe to live LiDAR scan data.
- Extracted minimum distance measurements from front, left and right sectors.
- Implemented preliminary movement recommendations using live sensor measurements.

### Gazebo Test Environment

Prepared a separate SDF test world containing the classroom model, test drone and GPU LiDAR sensor.

The test environment is maintained separately from the original classroom world.

## 4. Experiments and Testing

The following experiments and tests were performed:

- Sample-data obstacle detection and direction evaluation.
- Gazebo classroom environment loading.
- Test drone placement in the classroom environment.
- GPU LiDAR sensor configuration.
- LiDAR topic publication verification.
- ROS 2 bridge communication.
- Python subscription to live LiDAR scan messages.
- Front, left and right distance extraction.
- Movement recommendation generation using live measurements.
- Headless simulation testing of the LiDAR data pipeline.

**Example observed output:**

```text
Front: 4.78 m | Left: 6.96 m | Right: 6.21 m
Path clear. Move forward.
```

The displayed values are example live measurements observed during testing.

## 5. Files in This Module

| File | Description |
|---|---|
| `scripts/obstacle_detection.py` | Initial sample-data obstacle detection and handling prototype. |
| `scripts/lidar_obstacle_node.py` | ROS 2 Python node for processing live LiDAR scan data. |
| `worlds/obstacle_test_world_lidar.sdf` | Gazebo classroom test environment with test drone and GPU LiDAR. |
| `obstacle_list.md` | Inventory of identified classroom obstacles and navigation considerations. |
| `screenshots/` | Screenshots documenting the simulation and sensor-processing tests. |

## 6. Current Limitations

- **Gazebo GUI:** The graphical interface becomes unstable when LiDAR is enabled. Stable visualisation is still being investigated.
- **Obstacle identification:** The current implementation processes distance measurements rather than classifying individual objects.
- **Movement control:** The Python node generates movement recommendations but does not directly control the drone.
- **Threshold calibration:** Safety-distance values are preliminary and require further validation.

## 7. Weekly Progress Summary

| Task | Status |
|---|---|
| Classroom environment inspection | Completed |
| Obstacle identification and inventory preparation | Completed |
| Obstacle-handling approach development | Completed |
| Initial Python obstacle detection prototype | Completed |
| Gazebo test environment preparation | Completed |
| Test drone and GPU LiDAR configuration | Completed |
| LiDAR topic publication verification | Completed |
| ROS 2–Gazebo bridge communication | Completed |
| Live LiDAR data processing using Python | Completed |
| Front, left and right distance extraction | Completed |
| Preliminary movement recommendation logic | Completed |
| Stable Gazebo GUI LiDAR visualisation | In progress |
| Integration with the team's drone navigation system | Pending |

## 8. Future Work

- Resolve the Gazebo GUI stability issue during LiDAR visualisation.
- Integrate the obstacle-detection output with the team's drone navigation system.
- Test obstacle-handling decisions within the integrated simulation.
- Refine safety-distance thresholds through additional testing.
- Evaluate the approach with different obstacle configurations.

## 9. Current Status

The obstacle inventory, initial Python prototype and Gazebo LiDAR test environment have been developed. The LiDAR-to-ROS 2-to-Python data pipeline has also been tested successfully using live sensor measurements.

The module currently processes directional obstacle distances and generates preliminary movement recommendations. Further work is focused on graphical sensor visualisation, validation and integration with the drone navigation system.
