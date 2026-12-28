# Classroom Obstacle List

## 1. Environment
The sample indoor environment is a classroom containing walls, tables, chairs and benches.

This list is based on visual inspection of the existing Gazebo classroom model.

## 2. Identified Obstacles

| Obstacle | Observations | Navigation concerns |
|---|---|---|
| Walls | Form the classroom boundaries. | Maintain sufficient clearance and avoid collision. |
| Teacher's table | Located near the whiteboard; appears to extend to the floor. | Do not assume there is a passage underneath. |
| Teacher's chair | Located near the teacher's table. | Chair legs and narrow gaps may create collision risks. |
| Second table | Another table is present in the classroom. | Consider the tabletop, supporting legs and surrounding clearance. |
| Second chair | Located near the second table. | Check available space around its legs and nearby furniture. |
| Two benches | Two benches are present in the classroom. | Their length, supporting legs and surrounding clearance may restrict movement. |

## 3. Environment Observations

- The central floor area is relatively clear.
- Some furniture is positioned close to the right-side wall.
- Furniture legs create narrow gaps that should not automatically be considered safe passages.
- Overhead clearance must be checked before considering movement above furniture.

## 4. Obstacle Handling Considerations

1. Detect nearby obstacles and obtain distance information.
2. Stop when the available clearance is uncertain or insufficient.
3. Check the available space in alternative directions.
4. Consider the drone's dimensions and additional safety clearance.
5. Do not assume that a narrow gap is safe to pass through.
6. Resume movement only when a sufficiently clear route is identified.
7. If no safe route is available, remain stopped and reassess.

## 5. Limitations

- The obstacle names and descriptions are based on visual inspection.
- The COLLADA model uses generic geometry and node names, so individual furniture objects are not semantically identified by the inspection script.
- Exact obstacle dimensions and distances have not yet been measured.
- This document describes the sample classroom, not every possible indoor environment.
