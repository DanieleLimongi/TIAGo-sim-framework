from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # 1) nodo per la configurazione iniziale
        Node(
            package='tiago_pick_place',
            executable='sequential_initial_config_node',      # o 'initial_config_node' se così l'hai chiamato in CMake
            name='initial_pose_commander',
            output='screen'
        ),

        # 2) nodo state machine
        Node(
            package='tiago_pick_place',
            executable='state_machine_node',
            name='state_machine',
            output='screen'
        ),

        # 3) nodo che espone il servizio di pick&place
        Node(
            package='tiago_pick_place',
            executable='pick_place_executor',
            name='pick_place_executor',
            output='screen'
        ),
        # 4) nodo che pubblica lo stato dei giunti
        Node(
            package='tiago_pick_place',
            executable='joint_state_publisher',
            name='joint_state_publisher',
            output='log'
        ),
    ])
