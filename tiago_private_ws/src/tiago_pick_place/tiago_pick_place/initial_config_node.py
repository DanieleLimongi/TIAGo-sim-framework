import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger
from trajectory_msgs.msg import JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
from builtin_interfaces.msg import Duration

class InitialPoseCommander(Node):
    def __init__(self):
        super().__init__('initial_pose_commander')

        # action clients
        self.arm_client = ActionClient(
            self, FollowJointTrajectory,
            '/arm_controller/follow_joint_trajectory'
        )
        self.torso_client = ActionClient(
            self, FollowJointTrajectory,
            '/torso_controller/follow_joint_trajectory'
        )

        # service Trigger
        self.srv = self.create_service(
            Trigger,
            '/initial_config/trigger',
            self.handle_trigger
        )

        # timer one-shot per attendere che gli action server siano online
        self._startup_timer = self.create_timer(0.5, self._ready_to_serve)
        self._ready = False

    def _ready_to_serve(self):
        # annullo il timer one-shot
        self._startup_timer.cancel()

        ok_arm = self.arm_client.wait_for_server(timeout_sec=5.0)
        ok_torso = self.torso_client.wait_for_server(timeout_sec=5.0)
        if not ok_arm or not ok_torso:
            self.get_logger().error('Action server non disponibile, esco')
            rclpy.shutdown()
            return

        self._ready = True
        self.get_logger().info('InitialPoseCommander pronto a ricevere trigger')

    def handle_trigger(self, request, response):
        if not self._ready:
            response.success = False
            response.message = 'Nodo non pronto'
            return response

        def do_action(client, goal_msg):
            # IMPORTANTISSIMO: header.stamp per far partire la traiettoria subito
            goal_msg.trajectory.header.stamp = self.get_clock().now().to_msg()
            fut_goal = client.send_goal_async(goal_msg)
            rclpy.spin_until_future_complete(self, fut_goal)
            goal_handle = fut_goal.result()
            if not goal_handle.accepted:
                raise RuntimeError('Goal rifiutato')
            fut_res = goal_handle.get_result_async()
            rclpy.spin_until_future_complete(self, fut_res)
            # qui potresti controllare fut_res.result().error_code
            return

        try:
            # 1) Braccio iniziale
            arm1 = FollowJointTrajectory.Goal()
            arm1.trajectory.joint_names = [
                'arm_1_joint','arm_2_joint','arm_3_joint',
                'arm_4_joint','arm_5_joint','arm_6_joint','arm_7_joint'
            ]
            p1 = JointTrajectoryPoint()
            p1.positions = [0.00038, -0.00016, -0.000009,
                            -0.000061, 0.000044, 0.00196, 0.00042]
            p1.time_from_start = Duration(sec=3)
            arm1.trajectory.points = [p1]
            do_action(self.arm_client, arm1)
            self.get_logger().info('Braccio iniziale OK')

            # 2) Sollevamento torso
            torso = FollowJointTrajectory.Goal()
            torso.trajectory.joint_names = ['torso_lift_joint']
            p2 = JointTrajectoryPoint()
            p2.positions = [0.35]
            p2.time_from_start = Duration(sec=2)
            torso.trajectory.points = [p2]
            do_action(self.torso_client, torso)
            self.get_logger().info('Torso OK')

            # 3) Braccio finale
            arm2 = FollowJointTrajectory.Goal()
            arm2.trajectory.joint_names = arm1.trajectory.joint_names
            p3 = JointTrajectoryPoint()
            p3.positions = [0.07, 0.1, -3.1, 1.36, 2.05, 0.01, -0.05]
            p3.time_from_start = Duration(sec=4)
            arm2.trajectory.points = [p3]
            do_action(self.arm_client, arm2)
            self.get_logger().info('Braccio finale OK')

            response.success = True
            response.message = 'Initial configuration completata con successo'
        except Exception as e:
            response.success = False
            response.message = f'Errore durante init: {e}'

        return response

def main(args=None):
    rclpy.init(args=args)
    node = InitialPoseCommander()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
