# 🛸 Swarm of Drones
### Gamma 2 | Indoor Exploration and Search

**A ROS 2 and PX4-based multi-drone system for autonomous indoor exploration, navigation and target search.**

---

## 📌 Project Overview

Swarm of Drones is a collaborative robotics project focused on developing a system in which multiple autonomous drones work together to explore an environment and accomplish a shared objective.

**Gamma 2 focuses on Indoor Exploration and Search**, where drones are intended to navigate indoor environments, explore different rooms and corridors, identify obstacles, and search for specified targets.

The project aims to develop and simulate an indoor exploration system using ROS 2, PX4 Autopilot and Gazebo. It begins with a single-drone simulation to establish the basic exploration and search workflow, followed by the development of multi-drone coordination capabilities.

The long-term objective is to enable multiple drones to collaboratively explore an indoor environment while sharing information and coordinating their actions.

---

## 🎯 Project Objectives

- Develop a simulated indoor environment consisting of multiple rooms and connecting corridors.
- Enable autonomous drone navigation within indoor environments.
- Implement exploration strategies to identify and visit unexplored areas.
- Develop route-planning methods for movement between different locations.
- Investigate obstacle detection and avoidance techniques.
- Develop target-search and detection mechanisms.
- Explore communication and coordination between multiple drones.
- Evaluate the system through simulation and testing.

---

## 🏢 Proposed Indoor Environment

The project initially focuses on a single-floor indoor environment containing multiple rooms connected through corridors.

The environment will include:

- Rooms and enclosed spaces.
- Corridors and connecting pathways.
- Walls, doors and entrances.
- Obstacles placed at different locations.
- Specified target objects or search locations.

The environment will first be designed as a floor plan and subsequently recreated as a simulated 3D environment in Gazebo.

---

## ⚙️ System Workflow

The proposed system follows the workflow below:

1. **Environment Initialization:** Load the indoor environment and initialize the drone.
2. **Exploration Planning:** Identify unexplored rooms or areas and select the next exploration target.
3. **Route Planning:** Determine a suitable path from the drone's current position to the selected location.
4. **Obstacle Detection:** Identify obstacles along the planned path and determine an alternative route when necessary.
5. **Indoor Exploration:** Navigate through the selected room and systematically explore the area.
6. **Target Search:** Search for the specified target using an appropriate detection method.
7. **Information Update:** Record explored areas, target locations and relevant observations.
8. **Mission Completion:** Report the exploration progress and target-search result.

### System Workflow Diagram

```mermaid
flowchart TD
    A([Start]) --> B[Initialize Drone and Indoor Map]
    B --> C[Identify Unexplored Areas]
    C --> D{Unexplored Areas Available?}
    D -- Yes --> E[Select Next Area]
    E --> F[Plan Navigation Route]
    F --> G{Obstacle Detected?}
    G -- Yes --> H[Find Alternative Route]
    H --> F
    G -- No --> I[Navigate to Selected Area]
    I --> J[Explore the Area]
    J --> K[Search for Target]
    K --> L[Update Exploration Information]
    L --> C
    D -- No --> M[Report Mission Results]
    M --> N([End])
```

*This represents the proposed system logic. The final workflow may be refined during implementation.*

---

## 🧠 Core Modules

| Module | Description |
|---|---|
| Indoor Environment | Represents rooms, corridors, walls and pathways. |
| Exploration | Selects unexplored areas for exploration. |
| Navigation | Plans routes between different indoor locations. |
| Obstacle Avoidance | Identifies obstacles and determines alternative paths. |
| Target Detection | Searches for and identifies specified targets. |
| Multi-Drone Coordination | Enables information sharing and collaboration between drones. |
| Simulation and Testing | Evaluates system behaviour under different scenarios. |

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu 24.04 LTS | Development operating system |
| ROS 2 Jazzy | Robot communication and system integration |
| Python 3 | Algorithm development and scripting |
| PX4 Autopilot | Drone control and flight software |
| Gazebo Harmonic | 3D robotics simulation |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and team collaboration |

---

## 🏗️ Development Approach

The project follows an incremental development approach.

**Phase 1 – Research and Planning**
- Study indoor exploration techniques.
- Research navigation and route planning.
- Investigate obstacle avoidance and target-search methods.
- Define the proposed system workflow.

**Phase 2 – Simulation Environment**
- Design the indoor floor layout.
- Set up the ROS 2 and Gazebo environment.
- Integrate a simulated drone.
- Verify basic drone movement.

**Phase 3 – Individual Module Development**
- Develop exploration logic.
- Implement navigation and route planning.
- Investigate obstacle detection and avoidance.
- Develop target-search functionality.

**Phase 4 – System Integration**
- Combine the individual modules.
- Establish communication between system components.
- Test the integrated indoor exploration workflow.

**Phase 5 – Multi-Drone Coordination**
- Extend the system to multiple drones.
- Explore task allocation and coordination.
- Investigate information sharing between drones.

**Phase 6 – Testing and Evaluation**
- Conduct indoor exploration scenarios.
- Evaluate navigation and obstacle handling.
- Test target detection.
- Analyze performance and identify improvements.

---

## 📂 Repository Structure

```text
Swarm-of-Drones-Gamma-2/
│
├── README.md
│
├── Sprint-1/
│   ├── Exploration-Methods/
│   ├── Navigation/
│   ├── Indoor-Layout/
│   ├── Search-Strategy/
│   ├── Obstacle-Avoidance/
│   ├── Flowchart-and-Pseudocode/
│   ├── Testing/
│   └── Group-Demonstration/
│
├── Sprint-2/
│   ├── Simulation-Setup/
│   ├── Indoor-Environment/
│   ├── Exploration/
│   ├── Navigation/
│   ├── Obstacle-Avoidance/
│   ├── Target-Detection/
│   └── Testing/
│
├── Simulation/
│   ├── worlds/
│   ├── models/
│   └── launch/
│
├── Documentation/
│
└── References/
```

*The structure will evolve as development progresses.*

---

## 👥 Team Gamma 2

| Team Member | Primary Responsibility |
|---|---|
| Neha Nimmi | Indoor Exploration |
| Nighila K | Obstacle Detection and Avoidance |
| Niranjana Murali | Target Detection and Search |
| Riya Anish | Indoor Navigation and Route Planning |
| Thanha K | Indoor Environment and Floor Layout |
| Vygha Rajesh | Scrum Master, Simulation and System Integration |
| Varsha Krishnaveni | Simulation Testing and Validation |

---

## 📊 Project Management

The team uses GitHub to organize development activities and track sprint progress.

- **GitHub Issues:** Individual task allocation and tracking.
- **GitHub Projects:** Monitoring task progress.
- **Milestones:** Organizing work across development sprints.
- **Pull Requests:** Reviewing and integrating code contributions.
- **Documentation:** Maintaining research, implementation details and testing results.

---

## 🚀 Current Development Status

**Current focus: Indoor Simulation and Initial Development**

The initial phase focuses on research, planning and defining the system workflow. The next development phase focuses on establishing the Gazebo simulation environment, integrating a drone and beginning individual module development.

Implementation results, simulation demonstrations and testing evidence will be added as development progresses.

---

## 🔮 Future Scope

- Autonomous exploration of complex indoor environments.
- Collaborative exploration using multiple drones.
- Dynamic task allocation among drones.
- Real-time information sharing and map updates.
- Improved target detection and localization.
- Efficient navigation in environments with dynamic obstacles.
- Performance evaluation of multi-drone exploration strategies.

---

## 📚 References and Resources

- [ROS 2 Jazzy Documentation](https://docs.ros.org/en/jazzy/)
- [PX4 Autopilot Documentation](https://docs.px4.io/)
- [Gazebo Documentation](https://gazebosim.org/docs/)
- [Ubuntu Documentation](https://documentation.ubuntu.com/)
- [GitHub Documentation](https://docs.github.com/)

---

## 📄 License

This project is currently developed for academic and educational purposes as part of the Swarm of Drones project at Rajagiri School of Engineering & Technology (RSET).

---

<p align="center">
  **SWARM OF DRONES | GAMMA 2**
  <br/>
  *Exploring Indoor Environments Through Autonomous Collaboration*
</p>
