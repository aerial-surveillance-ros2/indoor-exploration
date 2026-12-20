# System Architecture

## 1. Overview

The proposed system consists of two autonomous drones operating in a shared indoor environment. Each drone performs exploration, navigation, obstacle handling and target search while sharing relevant information with the other drone.

## 2. Main Components

### Indoor Environment
Represents rooms, corridors, walls, entrances and obstacles.

### ROS 2
Provides communication between different software components and robotic systems.

### PX4 Autopilot
Handles drone flight control.

### Gazebo Harmonic
Provides the simulated indoor environment and drone models.

### Exploration Module
Selects areas that need to be explored.

### Navigation Module
Plans routes between indoor locations.

### Obstacle Avoidance Module
Handles obstacles along the planned route.

### Target Detection Module
Identifies possible trapped civilians and records their locations.

### Multi-Drone Coordination
Supports information sharing and coordination between both drones.

## 3. Proposed Architecture

```mermaid
flowchart TD
    A[Indoor Environment] --> B[ROS 2 System]
    B --> C[Drone 1]
    B --> D[Drone 2]

    C --> E[Exploration and Navigation]
    D --> F[Exploration and Navigation]

    E --> G[Obstacle Avoidance]
    F --> H[Obstacle Avoidance]

    G --> I[Target Detection]
    H --> J[Target Detection]

    I --> K[Information Sharing]
    J --> K

    K --> L[Rescue Information Report]
```

## 4. Integration

The individual modules will be integrated through ROS 2 communication mechanisms. The architecture will be updated as the implementation develops.
