#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from gazebo_ros_link_attacher.srv import Attach
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
from builtin_interfaces.msg import Duration

class GripperCloseAndAttach(Node):

    def __init__(self):
        super().__init__('gripper_close_attach_node')

        # Action client per il gripper
        self._grip_client = ActionClient(
            self, FollowJointTrajectory, '/gripper_controller/follow_joint_trajectory')
        self._grip_client.wait_for_server()

        # Service client per l’attach
        self._attach_client = self.create_client(Attach, '/attach')
        while not self._attach_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('In attesa del servizio /attach...')

        # Avvia la sequenza
        self.close_gripper()

    def close_gripper(self):
        goal = FollowJointTrajectory.Goal()
        goal.trajectory.joint_names = [
            'gripper_left_finger_joint',
            'gripper_right_finger_joint'
        ]

        point = JointTrajectoryPoint()
        point.positions = [0.041, 0.041]   # chiusura gripper
        point.time_from_start = Duration(sec=2)
        goal.trajectory.points = [point]

        self.get_logger().info('Invio goal di chiusura gripper...')
        self._send_goal_future = self._grip_client.send_goal_async(goal)
        self._send_goal_future.add_done_callback(self.on_grip_response)

    def on_grip_response(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Goal di chiusura gripper rifiutato.')
            rclpy.shutdown()
            return

        self.get_logger().info('Goal di chiusura gripper accettato.')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.on_grip_result)

    def on_grip_result(self, future):
        result = future.result().result
        self.get_logger().info('Gripper chiuso, eseguo attach...')
        self.call_attach_service()

    def call_attach_service(self):
        req = Attach.Request()
        # Modifica questi campi con i nomi dei tuoi modelli/link
        req.model_name_1 = 'tiago'
        req.link_name_1 = 'gripper_left_finger_link'
        req.model_name_2 = 'cocacola'
        req.link_name_2 = 'link'

        self.get_logger().info(
            f'Chiamo /attach: {req.model_name_1}.{req.link_name_1} → '
            f'{req.model_name_2}.{req.link_name_2}')
        future = self._attach_client.call_async(req)
        future.add_done_callback(self.on_attach_response)

    def on_attach_response(self, future):
        try:
            res = future.result()
            if res.ok:
                self.get_logger().info('Attach eseguito con successo!')
            else:
                self.get_logger().error('Attach fallito.')
        except Exception as e:
            self.get_logger().error(f'Errore nel servizio Attach: {e}')
        finally:
            rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    node = GripperCloseAndAttach()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
