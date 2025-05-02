from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tiago_head_scan',
            executable='head_scan_client',
            name='head_scan_client',
            output='screen'
        ),
        Node(
            package='tiago_head_scan',
            executable='aruco_detector_node',
            name='aruco_detector_node',
            output='screen'
        )
    ])
