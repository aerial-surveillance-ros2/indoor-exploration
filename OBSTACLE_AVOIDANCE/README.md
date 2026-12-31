# Obstacle Detection and Avoidance

Part of the **DROWN SWARM – Indoor Exploration and Search System**

## 1. Overview

This module focuses on identifying obstacles in an indoor environment and developing a basic obstacle-handling approach for safe drone navigation.

## 2. Assigned Responsibilities

- Identify obstacles in the sample indoor environment.
- Study obstacle-detection and avoidance approaches.
- Develop an initial Python obstacle-detection prototype.
- Process LiDAR sensor measurements.
- Evaluate available directions based on measured distances.

## 3. Work Completed

### Environment Inspection
- Inspected the classroom environment in Gazebo.
- Identified walls, tables, chairs and benches.
- Documented navigation concerns involving furniture, narrow gaps and overhead clearance.

### Obstacle Handling Approach

Developed a basic reactive approach:

1. Check the distance to nearby obstacles.
2. Stop if the forward path is blocked.
3. Evaluate alternative directions.
4. Compare available clearance.
5. Stop and reassess if no suitable direction is detected.

### Python Prototype

Created `obstacle_detection.py` using sample sensor readings to demonstrate basic obstacle-handling decisions.

### Live LiDAR Integration

- Configured a LiDAR sensor in the Gazebo test environment.
- Verified that Gazebo publishes LiDAR scan data on `/lidar`.
- Used `ros_gz_bridge` to transfer scan data into ROS 2.
- Developed `lidar_obstacle_node.py` to subscribe to the ROS 2 `/lidar` topic.
- Extracted minimum distance measurements for front, left and right sectors.
- Implemented preliminary movement recommendations based on a configurable safe-distance threshold.

**Example observed output:**

```text
Front: 4.78 m | Left: 6.96 m | Right: 6.21 m
Path clear. Move forward.
```

The above values are observed live sensor readings from the test setup.

## 4. Experiments and Testing

The following were tested:

- Sample-data obstacle-handling decisions.
- Gazebo LiDAR topic publication.
- ROS 2 bridge communication.
- Python subscription to live LiDAR scan messages.
- Front, left and right distance extraction.
- Preliminary movement recommendations using live measurements.

The Gazebo sensor pipeline was tested using headless simulation because the graphical interface experienced freezing issues when LiDAR was enabled.

## 5. Files in This Module

| File | Description |
|---|---|
| `obstacle_detection.py` | Initial sample-data obstacle-handling prototype. |
| `lidar_obstacle_node.py` | ROS 2 Python node for processing live LiDAR scan data. |
| `obstacle_list.md` | Inventory of identified classroom obstacles and navigation considerations. |

## 6. Current Limitations

- The live sensor pipeline has been tested with the test drone, not yet integrated with the complete team drone system.
- Specific classroom furniture detection has not yet been independently verified.
- Safe-distance and sector thresholds are preliminary.
- The current node provides movement recommendations but does not directly control drone movement.
- Complete obstacle avoidance and route-planning behaviour have not yet been validated.

## 7. Future Work

- Integrate the obstacle-detection node with the team's drone system.
- Coordinate sensor and navigation interfaces with other modules.
- Test obstacle handling against different obstacle configurations.
- Validate safe movement decisions through simulation.

## 8. Current Status

The obstacle inventory, initial sample-data prototype and preliminary live LiDAR-to-ROS 2-to-Python integration have been completed.

Integration with the complete team drone, further obstacle validation and system-level testing remain pending.
