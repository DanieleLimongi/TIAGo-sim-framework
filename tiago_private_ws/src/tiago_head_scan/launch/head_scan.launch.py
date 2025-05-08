from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tiago_head_scan',
            executable='head_movement_node',
            name='head_movement_node',
            output='screen'
        ),
        Node(
            package='tiago_head_scan',
            executable='aruco_detector_node',
            name='aruco_detector_node',
            output='screen'
        )
    ])
