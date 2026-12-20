# Proposed System Algorithm

## 1. Objective

The objective is to develop a two-drone system capable of exploring indoor environments, identifying possible trapped civilians and reporting their locations and possible rescue access routes.

## 2. Inputs

- Indoor environment map.
- Initial positions of both drones.
- Obstacle information.
- Target detection information.
- Available drone status and communication data.

## 3. Proposed Workflow

1. Initialize both drones and load the indoor environment map.
2. Divide the accessible indoor areas between the two drones.
3. Assign exploration areas to each drone.
4. Plan suitable navigation routes.
5. Navigate through the assigned rooms and corridors.
6. Detect obstacles and find alternative routes when necessary.
7. Search for possible trapped civilians.
8. Record the location of detected targets.
9. Share exploration status and detection information between drones.
10. Report detected locations and possible rescue access routes.
11. Continue until the assigned areas have been explored or the mission is stopped.

## 4. Pseudocode

```text
START

Load indoor environment map

Initialize Drone 1 and Drone 2

Divide indoor areas between both drones

WHILE mission is active

    FOR each drone

        Select assigned unexplored area

        Plan route to selected area

        WHILE navigating

            IF obstacle detected THEN
                Find alternative route
            ELSE
                Continue navigation
            END IF

        END WHILE

        Explore selected area

        Search for possible trapped civilians

        IF target detected THEN
            Record target location
            Share information with other drone
        END IF

        Update explored area status

    END FOR

    Share information between drones

END WHILE

Generate exploration and rescue information report

STOP
```

## 5. Expected Outputs

- Explored area information.
- Drone positions and status.
- Detected target locations.
- Obstacle information.
- Possible rescue access routes.
- Final mission report.

## 6. Assumptions and Limitations

- The initial environment is a single-floor indoor layout.
- The system initially focuses on two simulated drones.
- Target detection and localization methods are to be selected during development.
- Communication and coordination methods will be refined during implementation.
- The pseudocode represents the proposed workflow and is not yet an implemented autonomous algorithm.

## 7. Future Improvements

- Dynamic area allocation.
- Improved exploration strategies.
- Real-time map updates.
- Reliable inter-drone communication.
- Improved target localization and route planning.
