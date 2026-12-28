<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=venom&height=240&color=0:061426,50:103B60,100:087E8B&text=INDOOR%20EXPLORATION&fontSize=40&fontColor=FFFFFF&fontAlignY=40&desc=AUTONOMOUS%20MULTI-DRONE%20ALGORITHM%20DESIGN&descAlignY=62&animation=fadeIn" width="100%" alt="Indoor Exploration Project Banner"/>
</p><h1 align="center">SWARM OF DRONES</h1>
<h2 align="center">GAMMA 2 | INDOOR EXPLORATION AND SEARCH</h2><p align="center">
  <strong>ALGORITHM DESIGN • PSEUDOCODE • FLOWCHART • PYTHON IMPLEMENTATION</strong>
</p><p align="center">
  <img src="https://img.shields.io/badge/DOMAIN-AUTONOMOUS%20ROBOTICS-0A5275?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/ALGORITHM-GRAPH%20BASED-087E8B?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/LANGUAGE-PYTHON-306998?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/STATUS-INITIAL%20PROTOTYPE-D97706?style=for-the-badge"/>
</p><p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=18&duration=2500&pause=900&color=35D5D8&center=true&vCenter=true&width=800&lines=Explore+Intelligently.;Navigate+Systematically.;Detect+Potential+Targets.;Coordinate+Autonomously." alt="Animated project tagline"/>
</p>---

TABLE OF CONTENTS

- "01. Project Overview" (#01-project-overview)
- "02. Technical Contribution" (#02-technical-contribution)
- "03. Problem Definition" (#03-problem-definition)
- "04. Proposed System Architecture" (#04-proposed-system-architecture)
- "05. Integrated Algorithm" (#05-integrated-algorithm)
- "06. Algorithm Flowchart" (#06-algorithm-flowchart)
- "07. Pseudocode" (#07-pseudocode)
- "08. Python Implementation" (#08-python-implementation)
- "09. Computational Complexity" (#09-computational-complexity)
- "10. Testing and Validation" (#10-testing-and-validation)
- "11. Development Roadmap" (#11-development-roadmap)
- "12. Future Enhancements" (#12-future-enhancements)
- "13. Repository Structure" (#13-repository-structure)

---

01. PROJECT OVERVIEW

Swarm of Drones – Gamma 2: Indoor Exploration and Search focuses on the development of a coordinated autonomous drone system capable of exploring indoor environments and identifying possible search targets.

This documentation presents the algorithmic foundation developed for the project, concentrating on systematic exploration, graph-based navigation, task allocation, obstacle-handling logic, target-search operations, and information synchronization between two drones.

The proposed system considers an indoor environment consisting of multiple interconnected rooms and corridors. Two drones are expected to divide exploration tasks, navigate through assigned regions, collect environmental information, identify possible trapped civilians, and share their observations.

The central objective is to develop an organized decision-making framework that minimizes unnecessary repeated exploration while maintaining safe and systematic navigation.

The initial Python implementation serves as a demonstration of the underlying computational logic. Further integration with ROS 2, Gazebo, and PX4 is part of the planned development process.

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&height=3&color=0:087E8B,50:35D5D8,100:087E8B" width="100%"/>
</p>02. TECHNICAL CONTRIBUTION

This section documents the individual algorithmic contribution to the Gamma 2 project.

<table>
<tr>
<th>AREA</th>
<th>CONTRIBUTION</th>
</tr>
<tr>
<td>Algorithm Design</td>
<td>Integrated algorithm for two-drone indoor exploration and search.</td>
</tr>
<tr>
<td>Pseudocode</td>
<td>Structured representation of the exploration and decision-making process.</td>
</tr>
<tr>
<td>Flowchart</td>
<td>Visual representation of algorithmic operations and decision branches.</td>
</tr>
<tr>
<td>Path Planning</td>
<td>Graph-based navigation using Breadth-First Search.</td>
</tr>
<tr>
<td>Task Allocation</td>
<td>Division of exploration regions between two drones.</td>
</tr>
<tr>
<td>Obstacle Handling</td>
<td>Proposed obstacle assessment, stopping, and route-replanning logic.</td>
</tr>
<tr>
<td>Target Search</td>
<td>Proposed target observation and location-reporting workflow.</td>
</tr>
<tr>
<td>Complexity Analysis</td>
<td>Time and auxiliary space complexity evaluation.</td>
</tr>
<tr>
<td>Python Prototype</td>
<td>Initial executable demonstration of the graph-based exploration logic.</td>
</tr>
</table>03. PROBLEM DEFINITION

Indoor exploration presents several challenges that make autonomous navigation different from ordinary outdoor drone movement.

- Complex spatial layouts: Indoor environments contain rooms, corridors, walls, doors, and narrow passages.
- Limited environmental information: A drone may initially have only a partial representation of its surroundings.
- Physical obstacles: Furniture, equipment, and other objects can obstruct movement.
- Repeated exploration: Independent drones may unnecessarily visit the same locations.
- Navigation decisions: A blocked route requires the drone to reassess its path.
- Target identification: Possible trapped civilians must be detected and their estimated locations recorded.
- Coordination: Multiple drones must share information and divide tasks efficiently.

The algorithm addresses these challenges through a modular exploration framework that combines navigation, task management, environmental observations, and inter-drone information sharing.

04. PROPOSED SYSTEM ARCHITECTURE

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&height=45&color=0:103B60,100:087E8B&text=SYSTEM%20ARCHITECTURE&fontColor=FFFFFF&fontSize=19" width="100%" alt="System Architecture"/>
</p>The proposed algorithm consists of eight interconnected modules.

4.1 Indoor Environment Representation

The indoor environment is represented as a graph.

- Vertices represent rooms or navigation locations.
- Edges represent accessible connections between locations.
- Walls and blocked passages determine which connections are unavailable.

This representation provides the foundation for graph-based route planning.

4.2 Exploration Management

The exploration module maintains the status of indoor regions.

Each region is classified as:

- Unexplored
- Assigned
- Currently being explored
- Explored
- Inaccessible

This helps the system identify remaining exploration tasks.

4.3 Task Allocation

The task-allocation module distributes unexplored regions between the two drones.

The allocation process considers task availability, drone status, and shared exploration information.

The objective is to reduce duplicate assignments and improve exploration coverage.

4.4 Path Planning

Breadth-First Search (BFS) is proposed for finding routes in an unweighted indoor connectivity graph.

The algorithm explores connected locations level by level and returns a shortest path in terms of the number of edges.

4.5 Obstacle Detection and Avoidance

The obstacle-handling module is designed to evaluate sensor observations during navigation.

The initial research considers depth cameras, RGB-D cameras, and LiDAR.

An RGB-D camera is a proposed option because it provides both colour and depth information.

When an obstacle blocks the planned path, the drone should:

1. Stop or suspend movement.
2. Obtain updated environmental observations.
3. Reassess available clearance.
4. Calculate an alternative route.
5. Continue only when a safe path is established.

4.6 Target Search

The target-search module processes observations collected inside assigned regions.

It is designed to identify possible search targets, estimate their positions, and record relevant information.

A candidate detection must not automatically be treated as a verified trapped civilian.

4.7 Multi-Drone Synchronization

Both drones maintain shared information regarding:

- Explored locations.
- Assigned regions.
- Current positions.
- Detected obstacles.
- Possible target locations.
- Unreachable regions.

This shared information helps coordinate exploration activities.

4.8 Mission Reporting

At the end of exploration, the system is designed to prepare a mission report containing explored regions, possible target locations, inaccessible areas, and potential rescue access routes.

---

05. INTEGRATED ALGORITHM

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=2500&pause=800&color=35D5D8&center=true&vCenter=true&width=750&lines=THE+EXPLORATION+DECISION+ENGINE;FROM+MAP+INITIALIZATION+TO+MISSION+REPORT" alt="Algorithm heading animation"/>
</p>Input

- Indoor environment map.
- Two initialized drones.
- Room and corridor connectivity.
- Sensor observations.
- Exploration task information.

Output

- Explored-area information.
- Updated environmental representation.
- Possible target locations.
- Obstacle information.
- Possible rescue access routes.
- Final mission report.

Algorithm Workflow

STEP 01 | Environment Initialization

Load the indoor environment and initialize the graph representation containing rooms and corridors.

STEP 02 | Drone Initialization

Initialize both drones with their starting positions and operational states.

STEP 03 | Exploration State Initialization

Create a shared exploration table and mark reachable rooms as unexplored.

STEP 04 | Task Allocation

Identify available unexplored regions and assign different tasks to the two drones.

STEP 05 | Destination Selection

Each drone selects its next assigned exploration destination.

STEP 06 | Route Planning

Apply BFS to calculate a path from the current location to the selected destination.

STEP 07 | Route Validation

Check whether the destination is reachable and whether the calculated route is valid.

STEP 08 | Obstacle Assessment

Obtain sensor observations and evaluate the planned movement path.

STEP 09 | Route Replanning

If an obstacle blocks the path, stop movement, update environmental information, and calculate an alternative route.

STEP 10 | Indoor Exploration

Navigate to the assigned region and explore its accessible areas.

STEP 11 | Target Search

Process observations to identify possible targets and record their estimated locations.

STEP 12 | Information Synchronization

Update the shared exploration table and communicate new information between drones.

STEP 13 | Mission Completion

Check whether unexplored reachable regions remain. Continue exploration if tasks are available.

STEP 14 | Final Reporting

Generate a report containing exploration coverage, possible target locations, and inaccessible regions.

---

06. ALGORITHM FLOWCHART

<p align="center">
  <img src="algorithm/flowchart.png" alt="Two Drone Indoor Exploration Flowchart" width="100%"/>
</p><p align="center">
  <em>Figure 1: Integrated decision-making workflow for two-drone indoor exploration and search.</em>
</p>The flowchart illustrates the complete logical sequence:

- Environment and drone initialization.
- Exploration task allocation.
- Destination selection.
- BFS-based route planning.
- Route validation.
- Obstacle detection and replanning.
- Room exploration and target search.
- Information synchronization.
- Mission completion and final reporting.

07. PSEUDOCODE

ALGORITHM: TWO-DRONE INDOOR EXPLORATION

INPUT:
    Indoor environment graph G
    Initial positions of Drone 1 and Drone 2

OUTPUT:
    Explored regions
    Possible target locations
    Final mission report

BEGIN

    Load indoor environment G

    Initialize Drone 1 and Drone 2

    Initialize shared exploration table

    Mark reachable rooms as unexplored

    WHILE unexplored reachable rooms exist:

        Identify available drones

        Allocate different unexplored rooms
        to available drones

        FOR each available drone:

            Select assigned destination

            Calculate route using BFS

            IF route is unavailable:

                Report inaccessible destination
                Reassign exploration task
                CONTINUE

            END IF

            WHILE destination is not reached:

                Obtain sensor observations

                IF obstacle detected:

                    Stop movement

                    Update environmental information

                    Recalculate route

                    IF no safe route exists:

                        Report blockage
                        Reassign task
                        BREAK

                    END IF

                ELSE:

                    Move along planned route

                END IF

            END WHILE

            IF destination is reached:

                Explore assigned region

                Search for possible targets

                Record target observations

                Update shared exploration table

            END IF

        END FOR

        Synchronize information between drones

    END WHILE

    Generate final mission report

END

08. PYTHON IMPLEMENTATION

The initial Python prototype demonstrates the fundamental computational logic behind the proposed exploration approach.

Core Implementation Features

- Graph-based indoor environment representation.
- Breadth-First Search for path calculation.
- Two simulated drone objects.
- Basic exploration task allocation.
- Explored-location tracking.
- Modular obstacle-detection interface.
- Modular target-detection interface.
- Mission progress reporting.

Technology Used

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,vscode,git,github,linux" alt="Development technology icons"/>
</p>Technology| Application
Python 3| Algorithm development
BFS| Shortest-path demonstration
Graph structures| Indoor connectivity
Queue / deque| BFS traversal
Git| Version control
GitHub| Source-code management

Execute the Program

git clone <YOUR_REPOSITORY_URL>

cd indoor-exploration

python3 main.py

Implementation note: The current Python program is a standalone demonstration. Sensor-based obstacle detection, computer-vision target recognition, ROS 2 communication, Gazebo simulation, and PX4 flight control are not yet implemented in this prototype.

09. COMPUTATIONAL COMPLEXITY

Let:

- (V) = Number of vertices in the indoor graph.
- (E) = Number of edges in the indoor graph.

Component| Time Complexity| Auxiliary Space
Graph traversal| (O(V+E))| (O(V))
BFS path planning| (O(V+E))| (O(V))
Route reconstruction| (O(V))| (O(V))
Graph storage| (O(V+E))| (O(V+E))

BFS Complexity

Time Complexity:

[
O(V+E)
]

Auxiliary Space Complexity:

[
O(V)
]

BFS explores the graph level by level and finds a shortest path based on the number of edges when all edges have equal cost.

For weighted navigation environments, Dijkstra's algorithm or A* can be considered.

The complexity of obstacle detection and target recognition depends on the selected sensor, processing pipeline, and detection model. It must be evaluated after implementation.

10. TESTING AND VALIDATION

The following scenarios are proposed for evaluating the algorithm and its future simulation implementation.

Test Case| Expected Result
Basic room navigation| Drone reaches assigned destination
Multiple connected rooms| Valid exploration paths are calculated
Multiple unexplored regions| Tasks are distributed between drones
Duplicate task assignment| Shared task table prevents unnecessary overlap
Obstacle encountered| Drone stops and reassesses the path
Blocked corridor| Alternative route is considered
No safe route| Destination is reported as inaccessible
Possible target detected| Observation is recorded
Information synchronization| Shared exploration information is updated
Mission completion| Final report is generated

11. DEVELOPMENT ROADMAP

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&height=45&color=0:103B60,100:087E8B&text=IMPLEMENTATION%20ROADMAP&fontColor=FFFFFF&fontSize=19" width="100%"/>
</p>Phase 1 | Algorithm Development

- [x] Integrated exploration algorithm.
- [x] Pseudocode preparation.
- [x] Flowchart preparation.
- [x] Initial Python prototype.
- [x] BFS path-planning demonstration.
- [x] Initial complexity analysis.

Phase 2 | Simulation Development

- [ ] Indoor Gazebo world creation.
- [ ] ROS 2 node development.
- [ ] Single-drone simulation.
- [ ] Navigation testing.
- [ ] Obstacle-handling implementation.

Phase 3 | Multi-Drone Integration

- [ ] Second-drone integration.
- [ ] Multi-drone task allocation.
- [ ] Shared exploration information.
- [ ] Target-search integration.
- [ ] Communication and synchronization testing.

Phase 4 | System Evaluation

- [ ] Complete indoor exploration simulation.
- [ ] Exploration coverage evaluation.
- [ ] Navigation efficiency analysis.
- [ ] Obstacle avoidance validation.
- [ ] Target detection evaluation.
- [ ] Final system-level testing.

12. FUTURE ENHANCEMENTS

The algorithm provides a foundation for further development into a complete autonomous indoor exploration system.

Potential enhancements include:

- Dynamic Mapping: Integrating occupancy-grid mapping for representing previously unknown environments.
- Advanced Path Planning: Introducing A* or cost-aware route planning for more complex navigation.
- Intelligent Task Allocation: Improving task distribution based on distance, exploration time, and drone availability.
- Real-Time Obstacle Avoidance: Integrating depth-camera or LiDAR-based perception.
- Computer Vision: Developing target recognition using suitable image-processing and detection models.
- Communication Reliability: Improving coordination under communication delays or temporary failures.
- Mission Optimization: Evaluating coverage, time, and navigation efficiency.

13. REPOSITORY STRUCTURE

indoor-exploration/
│
├── README.md
│
├── algorithm/
│   └── flowchart.png
│
├── ALGORITHM.txt
├── PSEUDOCODE.txt
├── COMPLEXITY_ANALYSIS.txt
├── TEST_CASES.txt
│
└── main.py

---

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=21&duration=2500&pause=900&color=35D5D8&center=true&vCenter=true&width=780&lines=SYSTEMATIC+EXPLORATION.;INTELLIGENT+NAVIGATION.;COORDINATED+AUTONOMY." alt="Closing animation"/>
</p><p align="center">
  <strong>SWARM OF DRONES | GAMMA 2</strong><br/>
  <sub>INDOOR EXPLORATION AND SEARCH</sub><br/><br/>
  <i>Algorithm Design and Initial Python Implementation</i>
</p><p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&height=100&section=footer&color=0:087E8B,100:061426" width="100%"/>
</p>
