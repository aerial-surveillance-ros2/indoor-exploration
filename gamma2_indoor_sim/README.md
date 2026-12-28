# gamma2_indoor_sim

Gazebo Sim (`gz sim`) indoor world and dynamic scenario spawner built for WSL.

## Structure

- `worlds/gamma2_indoor.sdf` — Base indoor world (`floor`, `start_dock_D0`, `walls_OBS_01`, `furniture_OBS_02`, `sun`) using DART physics.
- `models/obstacle_OBS_03.sdf` — Orange box obstacle model (`0.45 x 0.45 x 0.7 m`).
- `models/target_beacon.sdf` — Red cylinder target beacon model (`radius 0.22 m`, `length 0.55 m`).
- `scripts/run_scenarios.py` — Spawns and clears dynamic entities via Gazebo Sim services.

## Run in WSL

1. Start Gazebo Sim with the base world:
   gz sim gamma2_indoor_sim/worlds/gamma2_indoor.sdf

2. In a second WSL terminal, load any scenario:
   python3 gamma2_indoor_sim/scripts/run_scenarios.py base
   python3 gamma2_indoor_sim/scripts/run_scenarios.py obs_center
   python3 gamma2_indoor_sim/scripts/run_scenarios.py obs_shifted
   python3 gamma2_indoor_sim/scripts/run_scenarios.py beacon_east
   python3 gamma2_indoor_sim/scripts/run_scenarios.py beacon_west
