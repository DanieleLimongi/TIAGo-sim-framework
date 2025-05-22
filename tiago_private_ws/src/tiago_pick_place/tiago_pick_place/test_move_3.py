import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
from builtin_interfaces.msg import Duration

class CokePoseCommander(Node):
    def __init__(self):
        super().__init__('pose_commander')

        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')
        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory')

        self.arm_client.wait_for_server()
        self.torso_client.wait_for_server()

        self.get_logger().info('Sending first pose...')
        self.send_pose(
            # [ 0.33660411  [0.586471,   -0.11252406, -1.04435668,  1.48338172,  1.78080943, -1.11903484,  0.95202036]
            torso_pos=0.33660411,
            arm_pos=[0.586471,   -0.11252406, -1.04435668,  1.48338172,  1.78080943, -1.11903484,  0.95202036],
            duration_sec=4,
            callback=self.send_second_pose
        )

    def send_pose(self, torso_pos, arm_pos, duration_sec, callback=None):
        # --- Torso goal ---
        torso_goal = FollowJointTrajectory.Goal()
        torso_goal.trajectory.joint_names = ['torso_lift_joint']
        point_torso = JointTrajectoryPoint()
        point_torso.positions = [torso_pos]
        point_torso.time_from_start = Duration(sec=duration_sec)
        torso_goal.trajectory.points = [point_torso]

        # --- Arm goal ---
        arm_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names = [
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint',
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]
        point_arm = JointTrajectoryPoint()
        point_arm.positions = arm_pos
        point_arm.time_from_start = Duration(sec=duration_sec)
        arm_goal.trajectory.points = [point_arm]

        torso_future = self.torso_client.send_goal_async(torso_goal)
        arm_future = self.arm_client.send_goal_async(arm_goal)

        def check_result(fut):
            self.get_logger().info('First pose complete. Sending second pose...')
            if callback:
                callback()

        arm_future.add_done_callback(lambda fut: check_result(fut))

    def send_second_pose(self):
        self.send_pose(
            # [ 0.0451349,   [0.56823664,  0.2184319,  -1.64820061,  1.71800005, -1.38022554,  0.86275753, -1.53413195]
            torso_pos=0.0451349,
            arm_pos=[0.56823664,  0.2184319,  -1.64820061,  1.71800005, -1.38022554,  0.86275753, -1.53413195],
            duration_sec=4
        )

def main(args=None):
    rclpy.init(args=args)
    node = CokePoseCommander()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
