import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
from builtin_interfaces.msg import Duration

class InitialPoseCommander(Node):
    def __init__(self):
        super().__init__('initial_pose_commander')

        # Arm
        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')
        # Torso
        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory')

        self.send_trajectory()

    def send_trajectory(self):
        # Aspetta i server
        self.arm_client.wait_for_server()
        self.torso_client.wait_for_server()

        # --- Torso ---
        torso_goal = FollowJointTrajectory.Goal()
        torso_goal.trajectory.joint_names = ['torso_lift_joint']
        point_torso = JointTrajectoryPoint()
        point_torso.positions = [0.35]
        point_torso.time_from_start = Duration(sec=2)
        torso_goal.trajectory.points = [point_torso]

        # --- Arm ---
        arm_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names = [
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint', 
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]
        point_arm = JointTrajectoryPoint()
        point_arm.positions = [0.07, 0.1, -3.1, 1.36, 2.05, 0.01, -0.05]
        point_arm.time_from_start = Duration(sec=4)
        arm_goal.trajectory.points = [point_arm]

        # Invia i goal
        self.torso_client.send_goal_async(torso_goal)
        self.arm_client.send_goal_async(arm_goal)

def main(args=None):
    rclpy.init(args=args)
    node = InitialPoseCommander()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
