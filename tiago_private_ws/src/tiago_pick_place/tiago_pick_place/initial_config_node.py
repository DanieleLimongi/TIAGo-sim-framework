import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
from builtin_interfaces.msg import Duration

class InitialPoseCommander(Node):
    def __init__(self):
        super().__init__('initial_pose_commander')

        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')
        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory')

        self.initial_arm_done = False

        self.send_first_arm_position()

    def send_first_arm_position(self):
        self.arm_client.wait_for_server()

        initial_goal = FollowJointTrajectory.Goal()
        initial_goal.trajectory.joint_names = [
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint', 
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]
        point = JointTrajectoryPoint()
        point.positions = [
            0.0003836728901962516, -0.0001633239063343339, -9.037018213753356e-06,
            -6.145563957549172e-05, 4.409014973383307e-05,
            0.0019643255648595925, 0.0004167305736686444
        ]
        point.time_from_start = Duration(sec=3)
        initial_goal.trajectory.points = [point]

        future = self.arm_client.send_goal_async(initial_goal)
        future.add_done_callback(self.first_arm_goal_response)

    def first_arm_goal_response(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Initial arm goal was rejected.')
            return

        self.get_logger().info('Initial arm goal accepted, waiting for result...')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.initial_arm_done_callback)

    def initial_arm_done_callback(self, future):
        self.get_logger().info('Initial arm movement completed. Sending torso + final arm pose.')

        self.arm_client.wait_for_server()
        self.torso_client.wait_for_server()

        # --- Torso ---
        torso_goal = FollowJointTrajectory.Goal()
        torso_goal.trajectory.joint_names = ['torso_lift_joint']
        point_torso = JointTrajectoryPoint()
        point_torso.positions = [0.35]
        point_torso.time_from_start = Duration(sec=2)
        torso_goal.trajectory.points = [point_torso]

        # --- Final Arm Pose ---
        arm_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names = [
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint', 
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]
        point_arm = JointTrajectoryPoint()
        point_arm.positions = [0.07, 0.1, -3.1, 1.36, 2.05, 0.01, -0.05]
        point_arm.time_from_start = Duration(sec=4)
        arm_goal.trajectory.points = [point_arm]

        self.torso_client.send_goal_async(torso_goal)
        self.arm_client.send_goal_async(arm_goal)

def main(args=None):
    rclpy.init(args=args)
    node = InitialPoseCommander()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
