# 🚁 GAMMA 2
### Indoor Exploration and Search | Week 02 – Indoor Simulation & Drone Movement

<p align="center">
  <strong>Building an intelligent indoor exploration platform using ROS 2 Jazzy and Gazebo Harmonic.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/ROS-2%20Jazzy-22314E?style=for-the-badge&logo=ros">
  <img src="https://img.shields.io/badge/Gazebo-Harmonic-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge&logo=ubuntu">
  <img src="https://img.shields.io/badge/Python-3-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Status-Week%202%20Completed-success?style=for-the-badge">
</p>

---

## 📌 Project Overview

**Gamma 2 – Indoor Exploration and Search** is a robotics project focused on developing a drone-based indoor exploration and search system.

The second week of development focuses on establishing the simulation foundation by creating a custom indoor environment in Gazebo, integrating a drone model, and implementing basic waypoint-based movement using ROS 2.

The objective is to establish a functional simulation environment that serves as the foundation for future autonomous navigation, obstacle detection, and indoor search capabilities.

---

## 🎯 Week 02 Objectives

- Design and construct a custom indoor environment.
- Create floors, outer walls, and internal partitions.
- Develop and integrate a drone model into Gazebo.
- Establish communication between ROS 2 and Gazebo.
- Implement a Python-based drone movement controller.
- Execute predefined waypoint movements.
- Verify successful drone positioning inside the simulated environment.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu 24.04 | Operating System |
| ROS 2 Jazzy | Robotics middleware |
| Gazebo Harmonic (Sim 8) | 3D robotics simulation |
| Python 3 | Drone movement programming |
| SDF | Simulation and model description |
| ros_gz_bridge | ROS 2–Gazebo communication |

---

## 🏗️ Simulation Environment
<img width="1280" height="800" alt="oo" src="https://github.com/user-attachments/assets/2eef52cf-ea26-4b7e-ab5d-79134dfb1c09" />


A custom indoor environment was developed using Simulation Description Format (SDF).

### Environment Components

- 12 m × 8 m indoor floor.
- 3 m high outer walls.
- Internal partition walls.
- Room divider structures.
- Directional lighting and visual materials.
- Integrated drone model.



## 🚁 Drone Integration

A quadcopter-style drone model was created using SDF and integrated into the custom indoor environment.

The model includes:

- Central drone body.
- Four rotor-like visual components.
- Cross-shaped supporting arms.
- Defined initial simulation position.

The drone is currently implemented as a visual prototype for waypoint-based movement testing.


## 🧠 ROS 2-Based Drone Movement

A Python movement controller was developed to control the drone's position through the Gazebo `SetEntityPose` service.

### Movement Controller

**File:** `scripts/drone_movement.py`

The controller:

1. Establishes a ROS 2 service connection.
2. Identifies the drone model.
3. Sends position requests to Gazebo.
4. Executes a predefined sequence of waypoints.
5. Logs movement results in the terminal.

### Waypoint Navigation

The drone follows the following predefined positions:

| Waypoint | X | Y | Z |
|---|---:|---:|---:|
| Initial Position | -3.0 | 0.0 | 1.2 |
| Waypoint 1 | -2.0 | 1.0 | 1.2 |
| Waypoint 2 | 0.0 | 1.0 | 1.2 |
| Waypoint 3 | 0.0 | -1.0 | 1.2 |
| Waypoint 4 | -2.0 | -1.0 | 1.2 |
| Return Position | -3.0 | 0.0 | 1.2 |

---

## 📂 Project Structure

```text
gamma2_project/
│
├── worlds/
│   └── indoor_world.sdf
│
├── models/
│   └── drone/
│       ├── model.sdf
│       └── model.config
│
├── scripts/
│   └── drone_movement.py
│
├── screenshots/
│   ├── indoor_environment.png
│   ├── drone_model.png
│   ├── drone_integration.png
│   ├── drone_movement.png
│   └── terminal_output.png
│
└── README.md
```

---

## ⚙️ Installation and Execution

### 1. Source ROS 2

```bash
source /opt/ros/jazzy/setup.bash
```

### 2. Launch the Gazebo World

Open the custom indoor world using Gazebo Sim.

```bash
gz sim -r ~/gamma2_project/worlds/indoor_world.sdf
```

### 3. Start the ROS 2 Clock Bridge

```bash
ros2 run ros_gz_bridge parameter_bridge /clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock
```

### 4. Start the Gazebo Pose Service Bridge

```bash
ros2 run ros_gz_bridge parameter_bridge /world/indoor_world/set_pose@ros_gz_interfaces/srv/SetEntityPose@gz.msgs.Pose@gz.msgs.Boolean
```

### 5. Execute the Drone Controller

Open another terminal:

```bash
cd ~/gamma2_project/scripts

source /opt/ros/jazzy/setup.bash

python3 drone_movement.py
```

Observe the drone following its predefined waypoint sequence inside Gazebo.

---

## ✅ Week 02 Achievements

| Development Task | Status |
|---|---|
| Custom indoor world creation | ✅ Completed |
| Floor and wall construction | ✅ Completed |
| Drone model development | ✅ Completed |
| Drone integration into Gazebo | ✅ Completed |
| ROS 2–Gazebo communication | ✅ Completed |
| Python movement controller | ✅ Completed |
| Waypoint-based movement | ✅ Completed |
| Movement testing and verification | ✅ Completed |

### 🏆 Week 02 Outcome

Successfully established a custom indoor simulation environment and demonstrated ROS 2-based waypoint movement of a drone model in Gazebo Harmonic.

This implementation provides the initial simulation foundation for the Gamma 2 indoor exploration and search system.

---

## 🔭 Future Development

The next development stages will focus on improving the drone's capabilities:

- Realistic quadcopter physics and flight control.
- LiDAR or depth-camera integration.
- Indoor obstacle detection.
- Collision-aware navigation.
- Autonomous waypoint planning.
- Room-to-room exploration.
- Search and target identification.

---

## ⚠️ Current Implementation Limitations

The current drone is a visual prototype using Gazebo's entity-pose service for waypoint-based position changes.

It does not yet implement:

- Physical flight dynamics.
- Motor or rotor control.
- Autonomous obstacle avoidance.
- SLAM or autonomous mapping.

These capabilities are planned for subsequent development stages.

---

## 👨‍💻 Project Information

**Project:** Gamma 2 – Indoor Exploration and Search  
**Development Phase:** Week 02  
**Environment:** Ubuntu 24.04  
**Robotics Framework:** ROS 2 Jazzy  
**Simulation Platform:** Gazebo Harmonic  

---

<p align="center">
  <strong>GAMMA 2 — Building the Foundation for Intelligent Indoor Exploration.</strong>
  <br>
  <em>Explore. Navigate. Discover.</em>
</p>
