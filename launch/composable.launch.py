import launch
from launch_ros.actions import ComposableNodeContainer
from launch_ros.descriptions import ComposableNode
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    container = ComposableNodeContainer(
        name='mavros_container',
        namespace='mavros',
        package='rclcpp_components',
        executable='component_container',
        composable_node_descriptions=[
        ComposableNode(
            package='mavros_composable_node',
            plugin='mavros_composable_node::MavrosComposableNode',
            name='mavros_composable_node'),
        ComposableNode(
            package='mavros',
            plugin='mavros::uas::UAS',
            name='mavros',
            namespace='',
            parameters=[
                {'fcu_url': "udp://:14540@127.0.0.1:14557"},
                {'gcs_url': ""},
                {'tgt_system': 1},
                {'tgt_component': 1},
                {'log_output': "screen"},
                {'fcu_protocol': "v2.0"},
                {'respawn_mavros': "false"},
                {'namespace': "n1"},
                {'plugin_allowlist': ['sys_status']},
            ],
            extra_arguments=[{'use_intra_process_comms': True}]),
        ],
        output='screen'
    )

    return launch.LaunchDescription([container])