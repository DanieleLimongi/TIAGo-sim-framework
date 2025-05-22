import rclpy
from rclpy.node import Node
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration
from roboticstoolbox import ERobot
from spatialmath import SE3
import numpy as np

class MoveToFixedGoal(Node):
    def __init__(self):
        super().__init__('move_to_fixed_goal')

        # Carica URDF (modifica percorso!)
        urdf_path = '/home/rocco/Desktop/fondamenti_di_robotica/progetto/Tiago-Sim-Framework/tiago_private_ws/src/tiago_description/tiago_robot.urdf'
        self.robot = ERobot.URDF(urdf_path)
        self.get_logger().info("URDF TIAGo caricato correttamente.")

        # Action client
        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory')
        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')

        # Configurazione iniziale del robot
        self.q_start = np.array([0.35, 0.07, 0.1, -3.1, 1.36, 2.05, 0.01, -0.05])

        # Posa target vicina all'ArUco "C"
        position = [0.45, -0.25, 0.78]  # Posizione finale (modifica a seconda della scena)
        orientation = SE3.OA([0, 1, 0], [0, 0, -1])  # Orientamento: Z verso il basso
        self.target_pose = SE3(position) * orientation

        # Avvia
        self.execute_motion()

    def execute_motion(self):
        self.get_logger().info(f"Posizione target: {self.target_pose.t}")
        self.get_logger().info(f"Orientamento target:\n{self.target_pose.R}")

        # Inversione cinematica
        sol = self.robot.ik_LM(self.target_pose, q0=self.q_start, mask=[1, 1, 1, 1, 1, 1])

        if not sol.success:
            self.get_logger().error("IK fallita. Nessuna soluzione trovata.")
            return

        q_goal = sol.q
        print(f"Configurazione trovata:\n{q_goal}")
        self.send_trajectory([q_goal])

    def send_trajectory(self, q_traj):
        self.torso_client.wait_for_server()
        self.arm_client.wait_for_server()

        q = q_traj[0]

        # Torso
        torso_goal = FollowJointTrajectory.Goal()
        torso_goal.trajectory.joint_names = ['torso_lift_joint']
        torso_point = JointTrajectoryPoint()
        torso_point.positions = [q[0]]
        torso_point.time_from_start = Duration(sec=3)
        torso_goal.trajectory.points = [torso_point]

        # Braccio
        arm_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names = [
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint',
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]
        arm_point = JointTrajectoryPoint()
        arm_point.positions = q[1:].tolist()
        arm_point.time_from_start = Duration(sec=5)
        arm_goal.trajectory.points = [arm_point]

        self.torso_client.send_goal_async(torso_goal)
        self.arm_client.send_goal_async(arm_goal)
        self.get_logger().info("Traiettoria inviata.")

def main(args=None):
    rclpy.init(args=args)
    node = MoveToFixedGoal()
    rclpy.spin_once(node, timeout_sec=2.0)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()