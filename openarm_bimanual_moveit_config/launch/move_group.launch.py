# Copyright 2025 Enactic, Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchContext, LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from moveit_configs_utils import MoveItConfigsBuilder
from moveit_configs_utils.launches import generate_move_group_launch
from openarm_bringup.robot_launch import resolve_version


def move_group_spawner(context: LaunchContext, arm_type, use_fake_hardware,
                       left_can_interface, right_can_interface, can_fd):
    version = resolve_version(context.perform_substitution(arm_type))
    package = Path(get_package_share_directory("openarm_description"))
    entry = package / "assets/robot" / version / \
        "urdf" / f"{version.replace('.', '')}.urdf.xacro"
    mappings = {
        "arm_type": version,
        "bimanual": "true",
        "use_fake_hardware": context.perform_substitution(use_fake_hardware),
        "ros2_control": "true",
        "left_can_interface": context.perform_substitution(left_can_interface),
        "right_can_interface": context.perform_substitution(right_can_interface),
        "can_fd": context.perform_substitution(can_fd),
    }
    moveit_config = (
        MoveItConfigsBuilder(
            "openarm", package_name="openarm_bimanual_moveit_config")
        .robot_description(file_path=str(entry), mappings=mappings)
        .robot_description_semantic(file_path=f"config/{version}/openarm_bimanual.srdf")
        .joint_limits(file_path=f"config/{version}/joint_limits.yaml")
        .robot_description_kinematics(file_path=f"config/{version}/kinematics.yaml")
        .trajectory_execution(file_path=f"config/{version}/moveit_controllers.yaml")
        .planning_pipelines(pipelines=["ompl"], default_planning_pipeline="ompl")
        .to_moveit_configs()
    )
    return generate_move_group_launch(moveit_config).entities


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("arm_type", default_value="v10",
                              description="Arm type: v10/openarm_v1.0 or v20/openarm_v2.0"),
        DeclareLaunchArgument("use_fake_hardware", default_value="false"),
        DeclareLaunchArgument("left_can_interface", default_value="can0"),
        DeclareLaunchArgument("right_can_interface", default_value="can1"),
        DeclareLaunchArgument("can_fd", default_value="false"),
        OpaqueFunction(function=move_group_spawner, args=[
            LaunchConfiguration("arm_type"),
            LaunchConfiguration("use_fake_hardware"),
            LaunchConfiguration("left_can_interface"),
            LaunchConfiguration("right_can_interface"),
            LaunchConfiguration("can_fd"),
        ]),
    ])
