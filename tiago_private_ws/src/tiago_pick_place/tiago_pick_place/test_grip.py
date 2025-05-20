import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration
import sys

class GripperTest(Node):
    def __init__(self):
        super().__init__('test_gripper_node')
        self._client = ActionClient(self, FollowJointTrajectory, '/gripper_controller/follow_joint_trajectory')
        self._client.wait_for_server()
        self.send_goal(open_gripper=True)
        self.timer = self.create_timer(5.0, self.send_close_goal)

    def send_goal(self, open_gripper=True):
        goal = FollowJointTrajectory.Goal()
        goal.trajectory.joint_names = ['gripper_left_finger_joint', 'gripper_right_finger_joint']
        point = JointTrajectoryPoint()

        if open_gripper:
            point.positions = [0.035, 0.035]  # apertura
        else:
            point.positions = [0.0, 0.0]  # chiusura

        point.time_from_start = Duration(sec=2)
        goal.trajectory.points = [point]

        self._send_goal_future = self._client.send_goal_async(goal)
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def send_close_goal(self):
        self.get_logger().info('Sending closing goal...')
        self.send_goal(open_gripper=False)
        self.timer.cancel()  # stop timer

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Gripper goal rejected.')
        else:
            self.get_logger().info('Gripper goal accepted.')

def main(args=None):
    rclpy.init(args=args)
    node = GripperTest()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
