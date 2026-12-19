# ROS 2 packages for OpenArm robots

ROS 2 (Robot Operating System 2) is a modern, open-source framework for building robotic software: https://www.ros.org/

This repository provides ROS 2 integration packages. See the [documentation](https://docs.openarm.dev/software/ros2/install) for details.

## Calibrated V1 checkout

In this fork of [Enactic’s ROS 2 stack](https://github.com/enactic/openarm_ros2), I ported the hardware interface to ROS 2 Lyrical and traced empty joint lists at startup to controllers missing their parameter file.

| Engineering question | Implementation and checks |
| --- | --- |
| How does the driver handle two generations of ROS interfaces? | [Compatibility layer](openarm_hardware/include/openarm_hardware/interface_compat.hpp) · [Port and verification notes](docs/LYRICAL_PORT_20261210.md) |
| How do both arms start without actuating hardware? | [Launch configuration](openarm_bringup/openarm_bringup/robot_launch.py) · [Mock startup test](openarm_bringup/test/test_mock_launch.py) |
| How does MoveIt exercise the controllers? | [Demo launch test](openarm_bimanual_moveit_config/test/test_demo_launch.py) · [Integration tests and planning results](https://github.com/s0m3OnE47/robot-integration) |

### Workspace setup

[Launch files](openarm_bringup/launch) · [MoveIt configurations](openarm_bimanual_moveit_config/config) · [V1 hardware interface](openarm_hardware/src/v10_simple_hardware.cpp) · [Workspace dependencies](openarm.repos)

The [test workflow](.github/workflows/test.yml) uses the same revisions as `openarm.repos`.
For a new workspace, clone this repository under `src/openarm_ros2`, then run
`vcs import src < src/openarm_ros2/openarm.repos` from the workspace root.
Use one copy per package. The `openarm_hardware/` directory here contains
the ROS driver. [Mechanical hardware files](https://github.com/s0m3OnE47/openarm_hardware)
live in a separate repository.

Use this branch with the matching [V1 description](https://github.com/s0m3OnE47/openarm_description/tree/main) in the same colcon workspace. The [head geometry notes](https://github.com/s0m3OnE47/openarm_description/blob/main/docs/v1-head.md) explain the separate mechanical and optical frames. Rebuild both packages after updating.

RViz and mock controllers start with the arms down. For inspection only, shoulder J1 is +0.878 rad on the left and −0.878 rad on the right. Both elbows use J4 = 0.050 rad. This display pose differs from all-zero encoder angles and from the gravity reference for a straight elbow. Never use the inspection offsets to reset the motors. The real hardware holds its measured position on activation.

## Related links

- 📚 Read the [documentation](https://docs.openarm.dev/software/ros2/install)
- 💬 Join the community on [Discord](https://discord.gg/FsZaZ4z3We)
- 📬 Contact us through <openarm@enactic.ai>

## License

[Apache License 2.0](LICENSE)

Copyright 2025 Enactic, Inc.

## Code of Conduct

All participation in the OpenArm project is governed by our [Code of Conduct](CODE_OF_CONDUCT.md).
