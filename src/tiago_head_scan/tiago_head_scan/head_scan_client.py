import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
from trajectory_msgs.msg import JointTrajectory

class HeadScanClient(Node):
    def __init__(self):
        super().__init__('head_scan_client')
        self._action_client = ActionClient(self, FollowJointTrajectory, '/head_controller/follow_joint_trajectory')

    def send_goal(self):
        goal_msg = FollowJointTrajectory.Goal()

        goal_msg.trajectory = JointTrajectory()
        goal_msg.trajectory.joint_names = ['head_1_joint', 'head_2_joint']

        # Movimento testa: sinistra → destra (head_1_joint), fisso head_2_joint
        point1 = JointTrajectoryPoint()
        point1.positions = [0.217, -0.57]
        point1.time_from_start.sec = 2

        point2 = JointTrajectoryPoint()
        point2.positions = [-0.217, -0.57]
        point2.time_from_start.sec = 4

        goal_msg.trajectory.points = [point1, point2]

        self._action_client.wait_for_server()
        self._send_goal_future = self._action_client.send_goal_async(goal_msg)
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Goal rejected.')
            return

        self.get_logger().info('Goal accepted.')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info('Head scan completed.')
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    node = HeadScanClient()
    node.send_goal()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
