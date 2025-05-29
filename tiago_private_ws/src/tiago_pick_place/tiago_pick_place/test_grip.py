import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
from builtin_interfaces.msg import Duration

class GripperOpenOnce(Node):
    def __init__(self):
        super().__init__('gripper_open_node')
        self._client = ActionClient(self, FollowJointTrajectory, '/gripper_controller/follow_joint_trajectory')
        self._client.wait_for_server()
        self.send_open_goal()

    def send_open_goal(self):
        goal = FollowJointTrajectory.Goal()
        goal.trajectory.joint_names = ['gripper_left_finger_joint', 'gripper_right_finger_joint']

        point = JointTrajectoryPoint()
        # point.positions = [0.041, 0.041]  # apertura completa
        point.positions = [0.044, 0.044]  # apertura completa
        point.time_from_start = Duration(sec=2)
        goal.trajectory.points = [point]

        self._send_goal_future = self._client.send_goal_async(goal)
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Gripper open goal rejected.')
            rclpy.shutdown()
            return

        self.get_logger().info('Gripper open goal accepted.')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.result_callback)

    def result_callback(self, future):
        result = future.result().result
        self.get_logger().info('Gripper action finished.')
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    node = GripperOpenOnce()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
