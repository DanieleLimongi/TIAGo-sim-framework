from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tiago_pick_place',
            executable='bringup_config_node',
            name='initial_pose_commander',
            output='screen'
        )
    ])
