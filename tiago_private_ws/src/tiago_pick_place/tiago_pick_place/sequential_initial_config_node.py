import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from std_srvs.srv import Trigger
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
import numpy as np

class JointTrajectorySender(Node):
    def __init__(self):
        super().__init__('joint_trajectory_sender')
        self.arm_done = False
        self.torso_done = False
        self.motion_done = False

        self.arm_client = ActionClient(
            self, FollowJointTrajectory,
            '/arm_controller/follow_joint_trajectory'
        )
        self.torso_client = ActionClient(
            self, FollowJointTrajectory,
            '/torso_controller/follow_joint_trajectory'
        )

        self.srv = self.create_service(
            Trigger,
            '/initial_config/trigger',
            self.handle_trigger
        )

        self.status_srv = self.create_service(
            Trigger, 
            '/initial_config/completed', 
            self.handle_motion_status
        )

        self.get_logger().info("Trigger per mettere in configurazione iniziale pronto.")

    def handle_trigger(self, request, response):
        self.get_logger().info("Ricevuto trigger, invio traiettoria...")
        self.execute_trajectory()
        response.success = True
        response.message = "Traiettoria inviata"
        return response

    def execute_trajectory(self):
        self.arm_client.wait_for_server()
        self.torso_client.wait_for_server()

        q_start = np.array([0.15, 0.5, -1.34, -0.48, 1.94, -1.49, 1.37, 0.0])
        q_intermedia = np.array([0.15, 0.00038, -0.00016, -0.000009, -0.000061, 0.000044, 0.00196, 0.00042])
        q_finale = np.array([0.35, 0.07, 0.1, -3.1, 1.36, 2.05, 0.01, -0.05])

        N = 50
        q_traj = np.vstack((
            np.linspace(q_start, q_intermedia, N),
            np.linspace(q_intermedia, q_finale, N)
        ))

        arm_goal = FollowJointTrajectory.Goal()
        torso_goal = FollowJointTrajectory.Goal()

        arm_goal.trajectory.joint_names = [
            'arm_1_joint','arm_2_joint','arm_3_joint',
            'arm_4_joint','arm_5_joint','arm_6_joint','arm_7_joint'
        ]
        torso_goal.trajectory.joint_names = ['torso_lift_joint']

        time_from_start = 0.0
        for q in q_traj:
            torso_point = JointTrajectoryPoint()
            arm_point = JointTrajectoryPoint()

            torso_point.positions = [q[0]]
            arm_point.positions = q[1:].tolist()

            time_from_start += 0.1
            sec = int(time_from_start)
            nsec = int((time_from_start % 1) * 1e9)

            torso_point.time_from_start.sec = sec
            torso_point.time_from_start.nanosec = nsec

            arm_point.time_from_start.sec = sec
            arm_point.time_from_start.nanosec = nsec

            torso_goal.trajectory.points.append(torso_point)
            arm_goal.trajectory.points.append(arm_point)

        arm_future = self.arm_client.send_goal_async(arm_goal)
        torso_future = self.torso_client.send_goal_async(torso_goal)

        arm_future.add_done_callback(self.arm_goal_response_callback)
        torso_future.add_done_callback(self.torso_goal_response_callback)

    def arm_goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal per braccio non accettato')
            return

        self.get_logger().info('Goal per braccio accettato, in attesa del risultato...')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.arm_result_callback)

    def torso_goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal per torso non accettato')
            return

        self.get_logger().info('Goal per torso accettato, in attesa del risultato...')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.torso_result_callback)

    def arm_result_callback(self, future):
        result = future.result().result
        self.arm_done = True
        self.check_all_movements_done()

    def torso_result_callback(self, future):
        result = future.result().result
        self.torso_done = True
        self.check_all_movements_done()

    def check_all_movements_done(self):
        if self.arm_done and self.torso_done:
            self.get_logger().info('Tiago in configurazione iniziale completata.')
            self.motion_done = True
            self.arm_done = False
            self.torso_done = False

    def handle_motion_status(self, request, response):
        if self.motion_done:
            response.success = True
            response.message = "Movimento complessivo completato"
            self.motion_done = False  # reset per eventuale prossimo uso
        else:
            response.success = False
            response.message = "Movimento non ancora finito"
        return response



def main(args=None):
    rclpy.init(args=args)
    node = JointTrajectorySender()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
