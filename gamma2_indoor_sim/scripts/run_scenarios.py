import subprocess
import sys
from pathlib import Path

WORLD = "gamma2_indoor"
ROOT = Path(__file__).resolve().parent.parent

SCENARIOS = {
    "base": [],
    "obs_center": [
        ("obstacle_OBS_03", ROOT / "models/obstacle_OBS_03.sdf", (0.15, 0.95, 0.35)),
    ],
    "obs_shifted": [
        ("obstacle_OBS_03", ROOT / "models/obstacle_OBS_03.sdf", (0.28, 1.15, 0.35)),
    ],
    "beacon_east": [
        ("target_beacon", ROOT / "models/target_beacon.sdf", (2.15, -3.15, 0.275)),
    ],
    "beacon_west": [
        ("target_beacon", ROOT / "models/target_beacon.sdf", (-2.75, -2.15, 0.275)),
    ],
}

def gz_service(service: str, reqtype: str, reptype: str, req: str) -> None:
    subprocess.run(
        [
            "gz", "service",
            "-s", service,
            "--reqtype", reqtype,
            "--reptype", reptype,
            "--timeout", "3000",
            "--req", req,
        ],
        check=False,
    )

def clear_dynamic_entities() -> None:
    for name in ("obstacle_OBS_03", "target_beacon"):
        gz_service(
            f"/world/{WORLD}/remove",
            "gz.msgs.Entity",
            "gz.msgs.Boolean",
            f'name: "{name}", type: MODEL',
        )

def apply_scenario(key: str) -> None:
    if key not in SCENARIOS:
        raise ValueError(f"Unknown scenario '{key}'. Choose from: {list(SCENARIOS)}")
    clear_dynamic_entities()
    for name, sdf_path, (x, y, z) in SCENARIOS[key]:
        req = (
            f'sdf_filename: "{sdf_path}", '
            f'name: "{name}", '
            f'pose: {{position: {{x: {x}, y: {y}, z: {z}}}}}'
        )
        gz_service(
            f"/world/{WORLD}/create",
            "gz.msgs.EntityFactory",
            "gz.msgs.Boolean",
            req,
        )

if __name__ == "__main__":
    scenario = sys.argv[1] if len(sys.argv) > 1 else "base"
    apply_scenario(scenario)
    print(f"Loaded scenario: {scenario}")
