
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&height=260&color=0:071526,45:123B63,100:087EAE&text=SWARM%20OF%20DRONES&fontColor=FFFFFF&fontSize=48&fontAlignY=42&desc=GAMMA%202%20%7C%20INDOOR%20EXPLORATION%20AND%20SEARCH&descSize=16&descAlignY=62&animation=fadeIn" width="100%"/>

### AUTONOMOUS INDOOR EXPLORATION | MULTI-DRONE ROBOTICS

<br/>

[![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy-22314E?style=for-the-badge&logo=ros&logoColor=white)](https://docs.ros.org/en/jazzy/)
[![PX4](https://img.shields.io/badge/PX4-Autopilot-005BAC?style=for-the-badge)](https://px4.io/)
[![Gazebo](https://img.shields.io/badge/Gazebo-Harmonic-7CB342?style=for-the-badge)](https://gazebosim.org/)
[![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)](https://ubuntu.com/)

<br/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=17&duration=3000&pause=1000&color=38BDF8&center=true&vCenter=true&width=650&lines=AUTONOMOUS+INDOOR+EXPLORATION;INTELLIGENT+NAVIGATION+AND+SEARCH;OBSTACLE+DETECTION+AND+AVOIDANCE;BUILDING+COLLABORATIVE+DRONE+SYSTEMS" />

<br/>

**Rajagiri School of Engineering & Technology | Swarm of Drones Project**

</div>

---

# 📌 Project Overview

**Swarm of Drones** is a collaborative robotics project focused on developing a system in which multiple autonomous drones work together to explore an environment and accomplish a shared objective.

**Gamma 2 focuses on Indoor Exploration and Search**, where drones are intended to navigate indoor environments, explore different rooms and corridors, identify obstacles, and search for specified targets.

The project aims to develop and simulate an indoor exploration system using **ROS 2, PX4 Autopilot and Gazebo**. It begins with a single-drone simulation to establish the basic exploration and search workflow, followed by the development of multi-drone coordination capabilities.

The long-term objective is to enable multiple drones to collaboratively explore an indoor environment while sharing information and coordinating their actions.

<div align="center">

| SYSTEM | DEVELOPMENT FOCUS |
|:---:|:---:|
| 🏢 | Indoor Environment |
| 🛸 | Autonomous Navigation |
| 🧭 | Exploration Planning |
| 🎯 | Target Search |
| 🤖 | Multi-Drone Coordination |

</div>

---

# 🎯 Project Objectives

- Develop a simulated indoor environment consisting of multiple rooms and connecting corridors.
- Enable autonomous drone navigation within indoor environments.
- Implement exploration strategies to identify and visit unexplored areas.
- Develop route-planning methods for movement between different locations.
- Investigate obstacle detection and avoidance techniques.
- Develop target-search and detection mechanisms.
- Explore communication and coordination between multiple drones.
- Evaluate the system through simulation and testing.

---

# 🏢 Proposed Indoor Environment

The project initially focuses on a single-floor indoor environment containing multiple rooms connected through corridors.

The environment will include:

- Rooms and enclosed spaces.
- Corridors and connecting pathways.
- Walls, doors and entrances.
- Obstacles placed at different locations.
- Specified target objects or search locations.

The environment will first be designed as a floor plan and subsequently recreated as a simulated 3D environment in Gazebo.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&height=45&color=0:123B63,100:087EAE&text=INDOOR%20ENVIRONMENT%20DESIGN&fontColor=FFFFFF&fontSize=18" width="100%"/>

</div>

**Proposed environment concept:**

```text
       INDOOR EXPLORATION ENVIRONMENT

 ┌────────────┬─────────────┬────────────┐
 │            │             │            │
 │   ROOM 1   │  CORRIDOR   │   ROOM 2   │
 │            │             │            │
 ├────────────┴──────┬──────┴────────────┤
 │                   │                   │
 │    CENTRAL        │     ROOM 3        │
 │    CORRIDOR       │                   │
 │                   │                   │
 ├───────────────────┴───────────────────┤
 │                                       │
 │              ROOM 4                   │
 │                                       │
 └───────────────────────────────────────┘
```

*Illustrative floor layout. The final environment will be developed and validated in Gazebo.*

---

# ⚙️ System Workflow

The proposed system follows a structured exploration and search process.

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
    A([START]) --> B[Initialize Drone and Indoor Map]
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
    M --> N([END])

    classDef start fill:#064E3B,stroke:#34D399,color:#fff
    classDef process fill:#123B63,stroke:#38BDF8,color:#fff
    classDef decision fill:#713F12,stroke:#FBBF24,color:#fff
    classDef end fill:#064E3B,stroke:#34D399,color:#fff

    class A,N start
    class B,C,E,F,H,I,J,K,L,M process
    class D,G decision
```

*This represents the proposed system logic. The final workflow may be refined during implementation.*

### System Architecture

The proposed architecture connects the simulation environment, flight-control system and individual exploration modules through ROS 2.

```mermaid
flowchart TB
    A["INDOOR ENVIRONMENT"] --> B["GAZEBO SIMULATION"]
    B --> C["PX4 AUTOPILOT"]
    C --> D["ROS 2 COMMUNICATION"]

    D --> E["EXPLORATION"]
    D --> F["NAVIGATION"]
    D --> G["OBSTACLE AVOIDANCE"]
    D --> H["TARGET DETECTION"]

    E --> I["MISSION COORDINATION"]
    F --> I
    G --> I
    H --> I

    I --> J["EXPLORATION RESULTS"]
    J --> K["MULTI-DRONE EXTENSION"]

    classDef base fill:#123B63,stroke:#38BDF8,color:#fff
    classDef modules fill:#172554,stroke:#60A5FA,color:#fff
    classDef output fill:#064E3B,stroke:#34D399,color:#fff

    class A,B,C,D base
    class E,F,G,H,I modules
    class J,K output
```

*Conceptual architecture. Actual ROS 2 nodes, topics, services and PX4 interfaces will be documented during integration.*

---

# 🧠 Core Modules

| Module | Description |
|:---|:---|
| 🏢 Indoor Environment | Represents rooms, corridors, walls and pathways. |
| 🧭 Exploration | Selects unexplored areas for exploration. |
| 🛸 Navigation | Plans routes between different indoor locations. |
| 🚧 Obstacle Avoidance | Identifies obstacles and determines alternative paths. |
| 🎯 Target Detection | Searches for and identifies specified targets. |
| 🤝 Multi-Drone Coordination | Enables information sharing and collaboration between drones. |
| 🧪 Simulation and Testing | Evaluates system behaviour under different scenarios. |

---

# 🛠️ Technology Stack

The project uses robotics middleware, flight-control software and a 3D simulation environment to develop and evaluate the proposed system.

<div align="center">

| TECHNOLOGY | PURPOSE |
|:---:|:---|
| ![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white) | Development operating system |
| ![ROS](https://img.shields.io/badge/ROS_2-22314E?style=flat-square&logo=ros&logoColor=white) | Robot communication and integration |
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | Algorithm development and scripting |
| ![PX4](https://img.shields.io/badge/PX4-005BAC?style=flat-square) | Drone control and flight software |
| ![Gazebo](https://img.shields.io/badge/Gazebo-7CB342?style=flat-square) | 3D robotics simulation |
| ![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white) | Development environment |
| ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) | Version control and collaboration |

</div>

| Technology | Version |
|:---|:---|
| Ubuntu | 24.04 LTS |
| ROS 2 | Jazzy |
| Python | Python 3 |
| PX4 Autopilot | PX4 |
| Gazebo | Harmonic |

---

# 🏗️ Development Approach

The project follows an incremental development approach, progressing from initial research to simulation, individual module implementation and multi-drone integration.

```mermaid
flowchart LR
    A["PHASE 1<br/>Research"] --> B["PHASE 2<br/>Simulation"]
    B --> C["PHASE 3<br/>Modules"]
    C --> D["PHASE 4<br/>Integration"]
    D --> E["PHASE 5<br/>Drone Swarm"]
    E --> F["PHASE 6<br/>Evaluation"]

    classDef phase fill:#123B63,stroke:#38BDF8,color:#fff
    class A,B,C,D,E,F phase
```

### Phase 1 – Research and Planning

- Study indoor exploration techniques.
- Research navigation and route planning.
- Investigate obstacle avoidance and target-search methods.
- Define the proposed system workflow.

### Phase 2 – Simulation Environment

- Design the indoor floor layout.
- Set up the ROS 2 and Gazebo environment.
- Integrate a simulated drone.
- Verify basic drone movement.

### Phase 3 – Individual Module Development

- Develop exploration logic.
- Implement navigation and route planning.
- Investigate obstacle detection and avoidance.
- Develop target-search functionality.

### Phase 4 – System Integration

- Combine the individual modules.
- Establish communication between system components.
- Test the integrated indoor exploration workflow.

### Phase 5 – Multi-Drone Coordination

- Extend the system to multiple drones.
- Explore task allocation and coordination.
- Investigate information sharing between drones.

### Phase 6 – Testing and Evaluation

- Conduct indoor exploration scenarios.
- Evaluate navigation and obstacle handling.
- Test target detection.
- Analyze performance and identify improvements.

---

# 📂 Repository Structure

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

*The repository structure will evolve as development progresses.*

---

# 👥 Team Gamma 2

The project is developed collaboratively, with individual responsibilities distributed across the major system modules.

| Team Member | Primary Responsibility |
|:---|:---|
| Neha Nimmi | Indoor Exploration |
| Nighila K | Obstacle Detection and Avoidance |
| Niranjana Murali | Target Detection and Search |
| Riya Anish | Indoor Navigation and Route Planning |
| Thanha K | Indoor Environment and Floor Layout |
| **Vygha Rajesh** | **Scrum Master, Simulation and System Integration** |
| Varsha Krishnaveni | Simulation Testing and Validation |

### Team Collaboration

Development activities are coordinated through GitHub to ensure task distribution, progress tracking, documentation and integration of contributions.

---

# 📊 Project Management

The team uses GitHub to organize development activities and track sprint progress.

| Tool | Purpose |
|:---|:---|
| GitHub Issues | Individual task allocation and tracking |
| GitHub Projects | Monitoring task progress |
| Milestones | Organizing work across development sprints |
| Pull Requests | Reviewing and integrating code contributions |
| Documentation | Maintaining research, implementation details and testing results |

The project follows collaborative development practices, allowing team members to work independently on assigned modules while maintaining a common repository.

---

# 🚀 Current Development Status

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=16&duration=2800&pause=1200&color=38BDF8&center=true&vCenter=true&width=600&lines=INDOOR+SIMULATION+AND+INITIAL+DEVELOPMENT;RESEARCH+AND+SYSTEM+PLANNING;PREPARING+FOR+MODULE+INTEGRATION" />

</div>

**Current focus: Indoor Simulation and Initial Development**

The initial phase focuses on research, planning and defining the system workflow. The next development phase focuses on establishing the Gazebo simulation environment, integrating a drone and beginning individual module development.

Implementation results, simulation demonstrations and testing evidence will be added as development progresses.

---

# 🔮 Future Scope

The project aims to extend the initial single-drone exploration system into a collaborative multi-drone framework.

- Autonomous exploration of complex indoor environments.
- Collaborative exploration using multiple drones.
- Dynamic task allocation among drones.
- Real-time information sharing and map updates.
- Improved target detection and localization.
- Efficient navigation in environments with dynamic obstacles.
- Performance evaluation of multi-drone exploration strategies.

---

# 📚 References and Resources

| Resource | Documentation |
|:---|:---|
| ROS 2 Jazzy | [Official Documentation](https://docs.ros.org/en/jazzy/) |
| PX4 Autopilot | [Official Documentation](https://docs.px4.io/) |
| Gazebo | [Official Documentation](https://gazebosim.org/docs/) |
| Ubuntu | [Official Documentation](https://documentation.ubuntu.com/) |
| GitHub | [Official Documentation](https://docs.github.com/) |

---

# 📄 License

This project is currently developed for academic and educational purposes as part of the Swarm of Drones project at Rajagiri School of Engineering & Technology (RSET).

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:087EAE,50:123B63,100:071526&height=130&section=footer" width="100%"/>

### 🛸 SWARM OF DRONES | GAMMA 2

**EXPLORING INDOOR ENVIRONMENTS THROUGH AUTONOMOUS COLLABORATION**

*Research · Simulation · Navigation · Intelligent Robotics*

**RAJAGIRI SCHOOL OF ENGINEERING & TECHNOLOGY**

</div>
