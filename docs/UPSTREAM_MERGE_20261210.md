# Upstream merge review, 2026-12-10

Local base: `6e9b964` (3 local commits on top of upstream `8f23aea`).
Upstream: `57576b7` (16 new commits).
Merge branch: `merge/upstream-20261210`.
Backup of the old `main`: `backup/pre-upstream-20261210`.

## Adopted from upstream

- **Launch refactor** into `openarm_bringup/openarm_bringup/robot_launch.py`,
  with `hardware_type`, `use_rviz`, shared setup for MoveIt and bringup, and
  the new launch tests.
- **V2.0 configuration** under `config/openarm_v2.0/` and the upstream
  `openarm_hardware/OpenArmHW` plugin. Both `OpenArmHW` and the local
  `OpenArm_v10HW` are exported, so V1 and V2 descriptions resolve.
- **Joint acceleration limits** for MoveIt (the local branch already had them;
  the upstream values were merged).
- **Gripper return-to-zero fix** from #105: the gripper target now goes through
  `joint_to_motor_radians(0.0)` instead of sending 0.044 rad to the motor.
- **`arm_prefix` controller loading** and **`can_fd` launch argument**, which
  the local branch had already developed; the merged launch now carries them
  through one shared path.

## Preserved from local work

- **V1 hardware safety**: `OpenArm_v10HW` keeps hold-on-activate, no yank to
  zero, freedrive, the gripper mapping, and CAN-FD support.
- **Gripper control**: the local `parallel_gripper_action_controller` with a
  1 mm `goal_tolerance` stays. Upstream's switch to
  `joint_trajectory_controller` / `FollowJointTrajectory` for the gripper was
  rejected because the local dedicated controller provides stall detection and
  matches the local `ParallelGripperCommand` MoveIt plugin.
- **Camera head**: the SRDF collision exclusions for `camera_head`,
  `camera_faceplate` and the neck brackets are carried into
  `config/openarm_v1.0/openarm_bimanual.srdf`.
- **Conservative finger acceleration**: 1.0 instead of 5.0 for the two finger
  joints.
- **Workspace defaults**: `arm_type=v10`, real hardware, `can_fd=false`, so the
  existing `scripts/openarm_pick.zsh` keeps working without extra arguments.

## Validation performed

- Python, YAML and XML in the changed packages parse cleanly.
- `openarm_description`, `openarm_bringup` and
  `openarm_bimanual_moveit_config` build with colcon.
- V1 and V2 `robot_description` load in `hardware_type:=external` mode.
- MoveIt `demo.launch.py` and standalone `move_group.launch.py` load all four
  controllers, including `ParallelGripperCommand` for both grippers.

## Not validated

- `openarm_hardware` does not compile on the installed ROS 2 Lyrical because
  `hardware_interface` 6.14 uses the new `InterfaceDescription` handle API,
  while this repo still exports raw `double*` interfaces. This is a pre-existing
  workspace issue, not introduced by the merge. It needs a separate port or the
  robot's original ROS 2 environment.
- The upstream launch tests could not run because `launch_pytest` is missing
  from the Python used by colcon.
- No robot motion, CAN test or hardware activation was performed.

## Not merged

- The separate `openarm_description` repository has 10 upstream commits and 72
  local commits (camera calibration). It was left untouched; the main workspace
  uses the local tree.
- `main` was not moved. The merge is on its own branch so it can be built and
  tested in the robot environment first.
