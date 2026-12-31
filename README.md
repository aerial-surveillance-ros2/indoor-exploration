
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=F2EEE5&height=12" width="100%"/>

<br/>

<sub>RAJAGIRI SCHOOL OF ENGINEERING & TECHNOLOGY</sub>

<br/><br/>

# SWARM OF DRONES

### GAMMA 02 / INDOOR EXPLORATION AND SEARCH.

<br/>

**AUTONOMOUS ROBOTICS · MULTI-AGENT SYSTEMS · INDOOR NAVIGATION**

<br/>

<img src="https://capsule-render.vercel.app/api?type=rect&color=F2EEE5&height=3" width="65%"/>

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Courier+Prime&size=16&duration=3500&pause=1200&color=BA572D&center=true&vCenter=true&width=650&lines=EXPLORING+THE+UNEXPLORED.;NAVIGATING+COMPLEX+INDOOR+ENVIRONMENTS.;BUILDING+COLLABORATIVE+AUTONOMOUS+SYSTEMS." />

<br/>

<img src="https://img.shields.io/badge/ROS_2-Jazzy-34342F?style=flat-square&logo=ros&logoColor=white"/>
<img src="https://img.shields.io/badge/PX4-Autopilot-34342F?style=flat-square"/>
<img src="https://img.shields.io/badge/Gazebo-Harmonic-34342F?style=flat-square"/>
<img src="https://img.shields.io/badge/Python-3-34342F?style=flat-square&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Ubuntu-24.04-34342F?style=flat-square&logo=ubuntu&logoColor=white"/>

<br/><br/>

**PROJECT SERIES / 2026–2027**

</div>

---

<div align="center">

### 01 / PROJECT INTRODUCTION

*Intelligence in motion. Collaboration in exploration.*

</div>

# Project Overview

Swarm of Drones is a collaborative robotics project focused on developing a system in which multiple autonomous drones work together to explore an environment and accomplish a shared objective.

**Gamma 2 focuses on Indoor Exploration and Search**, where drones are intended to navigate indoor environments, explore different rooms and corridors, identify obstacles, and search for specified targets.

The project aims to develop and simulate an indoor exploration system using **ROS 2, PX4 Autopilot and Gazebo**. It begins with a single-drone simulation to establish the basic exploration and search workflow, followed by the development of multi-drone coordination capabilities.

The long-term objective is to enable multiple drones to collaboratively explore an indoor environment while sharing information and coordinating their actions.

<br/>

<div align="center">

| 01 / EXPLORE | 02 / NAVIGATE | 03 / COORDINATE |
|:---:|:---:|:---:|
| Identify unexplored spaces | Plan efficient routes | Share information |
| `EXPLORATION` | `NAVIGATION` | `COLLABORATION` |

</div>

---

<div align="center">

### 02 / PROJECT OBJECTIVES

*The engineering goals behind the system.*

</div>

# Project Objectives

The primary objectives of Gamma 2 are:

- Develop a simulated indoor environment consisting of multiple rooms and connecting corridors.
- Enable autonomous drone navigation within indoor environments.
- Implement exploration strategies to identify and visit unexplored areas.
- Develop route-planning methods for movement between different locations.
- Investigate obstacle detection and avoidance techniques.
- Develop target-search and detection mechanisms.
- Explore communication and coordination between multiple drones.
- Evaluate the system through simulation and testing.

---

<div align="center">

### 03 / ENVIRONMENT DESIGN

*Understanding the space before exploring it.*

</div>

# Proposed Indoor Environment

The project initially focuses on a single-floor indoor environment containing multiple rooms connected through corridors.

The environment will include:

- Rooms and enclosed spaces.
- Corridors and connecting pathways.
- Walls, doors and entrances.
- Obstacles placed at different locations.
- Specified target objects or search locations.

The environment will first be designed as a floor plan and subsequently recreated as a simulated 3D environment in Gazebo.

### Conceptual Floor Layout

```text
       INDOOR EXPLORATION ENVIRONMENT

  ┌──────────────┬──────────────┬──────────────┐
  │              │              │              │
  │    ROOM 01   │  CORRIDOR    │   ROOM 02    │
  │              │              │              │
  ├──────────────┴──────┬───────┴──────────────┤
  │                     │                      │
  │   CENTRAL           │      ROOM 03         │
  │   CORRIDOR          │                      │
  │                     │                      │
  ├─────────────────────┴──────────────────────┤
  │                                            │
  │                 ROOM 04                    │
  │                                            │
  └────────────────────────────────────────────┘
```

<sub>FIGURE 01 / Illustrative single-floor environment. Final dimensions, room arrangements and obstacle placements will be determined during simulation development.</sub>

---

<div align="center">

### 04 / SYSTEM DESIGN

*From initialization to autonomous mission completion.*

</div>

# System Workflow

The proposed system follows a structured exploration and search process.

| Stage | Process | Description |
|:---:|:---|:---|
| 01 | Environment Initialization | Load the indoor environment and initialize the drone. |
| 02 | Exploration Planning | Identify unexplored rooms or areas and select the next exploration target. |
| 03 | Route Planning | Determine a suitable path from the drone's current position to the selected location. |
| 04 | Obstacle Detection | Identify obstacles along the planned path and determine an alternative route when necessary. |
| 05 | Indoor Exploration | Navigate through the selected room and systematically explore the area. |
| 06 | Target Search | Search for the specified target using an appropriate detection method. |
| 07 | Information Update | Record explored areas, target locations and relevant observations. |
| 08 | Mission Completion | Report the exploration progress and target-search result. |

### 4.1 / Exploration Workflow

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

    classDef start fill:#E9E2D5,stroke:#BA572D,color:#34342F
    classDef process fill:#F2EEE5,stroke:#77736A,color:#34342F
    classDef decision fill:#E9CBB8,stroke:#BA572D,color:#34342F

    class A,N start
    class B,C,E,F,H,I,J,K,L,M process
    class D,G decision
```

<sub>FIGURE 02 / Proposed exploration and target-search logic. The final workflow may be refined during implementation.</sub>

### 4.2 / Proposed System Architecture

The proposed architecture connects the simulation environment, flight-control system and individual exploration modules through ROS 2.

```mermaid
flowchart TB
    A["INDOOR ENVIRONMENT"] --> B["GAZEBO SIMULATION"]
    B --> C["PX4 AUTOPILOT"]
    C --> D["ROS 2 COMMUNICATION LAYER"]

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

    classDef infrastructure fill:#E9E2D5,stroke:#BA572D,color:#34342F
    classDef modules fill:#F2EEE5,stroke:#77736A,color:#34342F
    classDef output fill:#E4E8DC,stroke:#778568,color:#34342F

    class A,B,C,D infrastructure
    class E,F,G,H,I modules
    class J,K output
```

<sub>FIGURE 03 / Conceptual system architecture. Actual ROS 2 nodes, topics, services and PX4 interfaces will be documented during integration.</sub>

---

<div align="center">

### 05 / CORE ENGINEERING MODULES

*Independent capabilities. One integrated system.*

</div>

# Core Modules

| Module | Description |
|:---|:---|
| Indoor Environment | Represents rooms, corridors, walls and pathways. |
| Exploration | Selects unexplored areas for exploration. |
| Navigation | Plans routes between different indoor locations. |
| Obstacle Avoidance | Identifies obstacles and determines alternative paths. |
| Target Detection | Searches for and identifies specified targets. |
| Multi-Drone Coordination | Enables information sharing and collaboration between drones. |
| Simulation and Testing | Evaluates system behaviour under different scenarios. |

---

<div align="center">

### 06 / TECHNOLOGY & INFRASTRUCTURE

*The software ecosystem powering the system.*

</div>

# Technology Stack

The project combines robotics middleware, flight-control software and a 3D simulation environment to develop and evaluate the proposed system.

### Development Environment

| Technology | Version | Purpose |
|:---|:---|:---|
| Ubuntu | 24.04 LTS | Development operating system |
| ROS 2 | Jazzy | Robot communication and system integration |
| Python | Python 3 | Algorithm development and scripting |
| PX4 Autopilot | PX4 | Drone control and flight software |
| Gazebo | Harmonic | 3D robotics simulation |
| Visual Studio Code | Latest | Development environment |
| Git and GitHub | — | Version control and team collaboration |

### Technology Identification

<div align="center">

<img src="https://skillicons.dev/icons?i=ubuntu,ros,python,git,github,vscode&theme=light" />

</div>

---

<div align="center">

### 07 / DEVELOPMENT ROADMAP

*An incremental approach from research to collaborative autonomy.*

</div>

# Development Approach

The project follows an incremental development approach, progressing from initial research to simulation, individual module implementation and multi-drone integration.

```mermaid
flowchart LR
    A["01<br/>RESEARCH"] --> B["02<br/>SIMULATION"]
    B --> C["03<br/>MODULE DEVELOPMENT"]
    C --> D["04<br/>INTEGRATION"]
    D --> E["05<br/>DRONE SWARM"]
    E --> F["06<br/>EVALUATION"]

    classDef phase fill:#F2EEE5,stroke:#BA572D,color:#34342F
    class A,B,C,D,E,F phase
```

### PHASE 01 / Research and Planning

- Study indoor exploration techniques.
- Research navigation and route planning.
- Investigate obstacle avoidance and target-search methods.
- Define the proposed system workflow.

### PHASE 02 / Simulation Environment

- Design the indoor floor layout.
- Set up the ROS 2 and Gazebo environment.
- Integrate a simulated drone.
- Verify basic drone movement.

### PHASE 03 / Individual Module Development

- Develop exploration logic.
- Implement navigation and route planning.
- Investigate obstacle detection and avoidance.
- Develop target-search functionality.

### PHASE 04 / System Integration

- Combine the individual modules.
- Establish communication between system components.
- Test the integrated indoor exploration workflow.

### PHASE 05 / Multi-Drone Coordination

- Extend the system to multiple drones.
- Explore task allocation and coordination.
- Investigate information sharing between drones.

### PHASE 06 / Testing and Evaluation

- Conduct indoor exploration scenarios.
- Evaluate navigation and obstacle handling.
- Test target detection.
- Analyze performance and identify improvements.

---

<div align="center">

### 08 / REPOSITORY ORGANIZATION

*Structured development. Transparent collaboration.*

</div>

# Repository Structure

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

<sub>FIGURE 04 / Proposed repository organization. The structure will evolve as development progresses.</sub>

---

<div align="center">

### 09 / TEAM & COLLABORATION

*Seven contributors. One shared engineering objective.*

</div>

# Team Gamma 2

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

### Project Management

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

<div align="center">

### 10 / CURRENT DEVELOPMENT STATUS

</div>

# Current Development Status

**Current focus: Indoor Simulation and Initial Development**

The initial phase focuses on research, planning and defining the system workflow.

The next development phase focuses on:

- Establishing the Gazebo simulation environment.
- Integrating a simulated drone.
- Beginning individual module development.
- Testing the initial indoor exploration workflow.

Implementation results, simulation demonstrations and testing evidence will be added as development progresses.

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Courier+Prime&size=15&duration=3500&pause=1400&color=BA572D&center=true&vCenter=true&width=600&lines=RESEARCHING.;DESIGNING.;SIMULATING.;INTEGRATING." />

</div>

---

<div align="center">

### 11 / FUTURE DIRECTIONS

*From individual autonomy to collaborative intelligence.*

</div>

# Future Scope

The project aims to extend the initial single-drone exploration system into a collaborative multi-drone framework.

- Autonomous exploration of complex indoor environments.
- Collaborative exploration using multiple drones.
- Dynamic task allocation among drones.
- Real-time information sharing and map updates.
- Improved target detection and localization.
- Efficient navigation in environments with dynamic obstacles.
- Performance evaluation of multi-drone exploration strategies.

---

<div align="center">

### 12 / TECHNICAL REFERENCES

</div>

# References and Resources

| Resource | Documentation |
|:---|:---|
| ROS 2 Jazzy | [Official Documentation](https://docs.ros.org/en/jazzy/) |
| PX4 Autopilot | [Official Documentation](https://docs.px4.io/) |
| Gazebo | [Official Documentation](https://gazebosim.org/docs/) |
| Ubuntu | [Official Documentation](https://documentation.ubuntu.com/) |
| GitHub | [Official Documentation](https://docs.github.com/) |

---

<div align="center">

### 13 / PROJECT INFORMATION

</div>

# License and Academic Context

This project is currently developed for academic and educational purposes as part of the Swarm of Drones project at **Rajagiri School of Engineering & Technology (RSET)**.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=F2EEE5&height=3" width="100%"/>

<br/>

<sub>RAJAGIRI SCHOOL OF ENGINEERING & TECHNOLOGY</sub>

# SWARM OF DRONES

### GAMMA 02

**INDOOR EXPLORATION AND SEARCH**

<br/>

*Exploring indoor environments through autonomous collaboration.*

<br/>

`RESEARCH` &nbsp; / &nbsp; `SIMULATION` &nbsp; / &nbsp; `NAVIGATION` &nbsp; / &nbsp; `AUTONOMY`

<br/>

<sub>ENGINEERED THROUGH COLLABORATION.</sub>

<br/>

<img src="https://capsule-render.vercel.app/api?type=rect&color=F2EEE5&height=12" width="100%"/>

</div>
