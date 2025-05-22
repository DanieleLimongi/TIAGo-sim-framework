#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.action import ActionClient
from std_msgs.msg import String
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
from builtin_interfaces.msg import Duration

# impostazioni
OPEN_POS   = 0.044        # apertura massima dita (m)
CLOSE_POS  = 0.033        # serraggio lattina (m)
MOVE_TIME  = 2.0          # durata del movimento (s)

class GripperController(Node):
    """Nodo che apre/chiude il gripper su comando testuale."""
    def __init__(self):
        super().__init__('gripper_controller_node')

        # --- action client gripper ------------------------------------------------
        self.client = ActionClient(
            self, FollowJointTrajectory,
            '/gripper_controller/follow_joint_trajectory')
        self.client.wait_for_server()

        # --- subscriber comandi ---------------------------------------------------
        self.create_subscription(
            String, '/gripper_cmd',
            self.cmd_cb, qos_profile_sensor_data)

        self.get_logger().info('GripperController pronto. Avvio apertura iniziale.')
        self.send_gripper_goal(OPEN_POS)

    # --------------------------------------------------------------------------
    def cmd_cb(self, msg: String):
        cmd = msg.data.strip().lower()
        if cmd == 'open':
            self.get_logger().info('Comando OPEN ricevuto')
            self.send_gripper_goal(OPEN_POS)
        elif cmd == 'close':
            self.get_logger().info('Comando CLOSE ricevuto')
            self.send_gripper_goal(CLOSE_POS)
        else:
            self.get_logger().warn(f'Comando sconosciuto: {cmd}')

    # --------------------------------------------------------------------------
    def send_gripper_goal(self, pos: float):
        goal = FollowJointTrajectory.Goal()
        goal.trajectory.joint_names = [
            'gripper_left_finger_joint',
            'gripper_right_finger_joint'
        ]

        pt = JointTrajectoryPoint()
        pt.positions       = [pos, pos]
        pt.time_from_start = Duration(sec=int(MOVE_TIME))
        goal.trajectory.points = [pt]

        self.client.send_goal_async(goal)

# --------------------------------------------------------------------------
def main():
    rclpy.init()
    node = GripperController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()