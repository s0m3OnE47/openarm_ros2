# ROS 2 packages for OpenArm robots

ROS 2 (Robot Operating System 2) is a modern, open-source framework for building robotic software: https://www.ros.org/

This repository provides ROS 2 integration packages. See the [documentation](https://docs.openarm.dev/software/ros2/install) for details.

## Calibrated V1 checkout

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
