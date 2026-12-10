# ROS 2 Lyrical port, 2026-12-10

Follow-up to [UPSTREAM_MERGE_20261210.md](UPSTREAM_MERGE_20261210.md), which
left two items blocked: `openarm_hardware` did not compile against the
installed ROS 2 Lyrical, and the upstream launch tests could not run.

## What was wrong

1. **`hardware_interface` 6.14 replaced the interface API.** A hardware
   component can no longer export an interface that points at its own memory
   (`StateInterface(joint, "position", &array[i])`). Handles now hold the
   value themselves, the base class creates them from the URDF, and the
   component copies values in and out each cycle.
2. **Controllers are separate nodes in this version.** They do not inherit
   the controller manager's parameters, so every controller except
   `joint_state_broadcaster` failed with `Length of parameter 'joints' is '0'`.

## Changes

| File | Change |
|---|---|
| `openarm_hardware/include/openarm_hardware/interface_compat.hpp` | New. Selects the value-handle API on `hardware_interface >= 6.14`, the pointer API otherwise. |
| `openarm_hardware/src/v10_simple_hardware.cpp`, `openarm_simple_hardware.cpp` (+ headers) | On the new API, map the base class handles by joint name once, publish states in `read()`, pull commands in `write()`, seed commands from the encoders on configure and activate, and skip a handle that still holds NaN. |
| `openarm_bringup/openarm_bringup/robot_launch.py` | Pass the controllers file to the spawner with `-p`. |
| `openarm_bringup/test/test_mock_launch.py` | Ask for mock hardware explicitly instead of relying on the workspace default. |
| `openarm_bimanual_moveit_config/test/test_demo_launch.py` | Same, for the MoveIt demo test. |
| `openarm_bimanual_moveit_config/config/openarm_v2.0/moveit_controllers.yaml` | Gripper group uses `ParallelGripperCommand` / `gripper_cmd`, which is what the loaded controller actually serves. |
| `openarm_bringup/ament_flake8.ini`, `CMakeLists.txt` | Distro flake8 rules with only Q000 ignored, since upstream uses double quotes. |
| `openarm_description/ament_flake8.ini`, `CMakeLists.txt`, `assets/__init__.py` | Same lint treatment in the description clone; the usage docstring now has a summary line. |

The arrays (`pos_states_`, `pos_commands_`, ...) remain the single source of
truth, so `read()`, `write()`, freedrive and the hold-on-activate path keep
their previous logic. The seeding in `sync_state_from_motors()` still runs
before `enable_all()`, so the arm is never commanded to zero from a non-zero
pose.

## Verified

- `colcon build` for all five packages; `openarm_hardware` compiles without
  warnings under `-Wall -Wextra -Wpedantic`.
- `openarm_bringup` test suite: 15 tests, 0 failures, including the three
  upstream launch tests that could not run before (`test_mock_launch` with
  four bringup variants, `test_external_launch`, `test_real_description_launch`).
- Real hardware plugin on virtual CAN (`vcan_left`, `vcan_right`, CAN 2.0):
  `Mapped 24 state and 24 command interfaces for 8 joints` per arm, all five
  controllers active, `/joint_states` publishing finite values.
- `openarm_bimanual_moveit_config`: demo launch test plans and executes on
  mock hardware (6 cases, 0 failures). This needed one config fix: the V2.0
  MoveIt controller list sent gripper goals to a `follow_joint_trajectory`
  server, but the loaded gripper controller only serves `gripper_cmd`. V2.0
  now uses `ParallelGripperCommand` like V1.0.

## Not verified

- No real arm motion, no real CAN traffic. The CAN and motor paths are the
  same code as before the port; only the interface plumbing changed.
- The old pointer API is untested here: its headers are not installed on this
  machine, so that branch of `interface_compat.hpp` has never been compiled.
- `openarm_description` still reports 14 pre-existing lint findings (four long
  lines, import order, docstring style, `F821` in `.cmake-format.py`). They
  predate this work and are in upstream files.

## Still open

- The `openarm_description` clone is 72 upstream commits behind with 21
  conflicting files, and local camera calibration work in progress. Merging it
  needs its own pass with the camera files at hand.
- `main` is local only, not pushed.
