from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import XMLLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    cam_pkg_dir = Path(get_package_share_directory("cam_sensor_kit_launch"))

    default_params_file = cam_pkg_dir / "config" / "sensors" / "cam" / "v4l2_camera.param.yaml"
    foxglove_launch_file = PathJoinSubstitution(
        [FindPackageShare("foxglove_bridge"), "launch", "foxglove_bridge_launch.xml"]
    )

    camera_namespace = LaunchConfiguration("camera_namespace")
    params_file = LaunchConfiguration("params_file")
    enable_foxglove = LaunchConfiguration("enable_foxglove")

    camera_namespace_arg = DeclareLaunchArgument(
        "camera_namespace",
        default_value="/sensing/cam",
        description="Namespace for the v4l2 camera node",
    )
    params_file_arg = DeclareLaunchArgument(
        "params_file",
        default_value=str(default_params_file),
        description="Path to v4l2 camera parameter file",
    )
    enable_foxglove_arg = DeclareLaunchArgument(
        "enable_foxglove",
        default_value="true",
        description="Launch foxglove bridge",
    )

    v4l2_camera = Node(
        package="v4l2_camera",
        executable="v4l2_camera_node",
        namespace=camera_namespace,
        name="v4l2_camera_node",
        output="screen",
        parameters=[params_file],
    )

    foxglove_bridge = IncludeLaunchDescription(
        XMLLaunchDescriptionSource(foxglove_launch_file),
        condition=IfCondition(enable_foxglove),
    )

    return LaunchDescription(
        [
            camera_namespace_arg,
            params_file_arg,
            enable_foxglove_arg,
            v4l2_camera,
            foxglove_bridge,
        ]
    )
