import rclpy
from rclpy.node import Node
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration
from roboticstoolbox import ERobot, IK_QP
import roboticstoolbox as rtb
from spatialmath import SE3
import numpy as np
import os

class MoveToFixedGoal(Node):
    def __init__(self):
        super().__init__('move_to_fixed_goal')

        # Caricamento URDF
        urdf_path = '/home/rocco/Desktop/fondamenti_di_robotica/progetto/Tiago-Sim-Framework/tiago_private_ws/src/tiago_description/tiago_robot.urdf'
        self.robot = ERobot.URDF(urdf_path)
        self.get_logger().info("URDF TIAGo caricato correttamente.")

        # Action clients separati per torso e braccio
        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory')
        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')

        # Configurazione iniziale (torso + braccio)
        self.q_start = np.array([0.35, 0.07, 0.1, -3.1, 1.36, 2.05, 0.01, -0.05])
        # x=0.61, y=-0.25, z=0.74
        # Cocacola: Base Frame Pos: x=0.61, y=0.09, z=0.89
        # self.goal_position = [0.61, 0.09, 0.89]  # posizione finale del braccio
        # self.goal_position = [0.2,-0.6, 1.6]
        self.goal_position = [0.5, -0.2, 0.5]
        ## self.goal_position = self.robot.fkine(self.q_start).A[:3, 3].tolist()
        self.get_logger().info(f"Posizione iniziale: {self.q_start}")
        self.get_logger().info(f"Posizione finale: {self.goal_position}")

        # Avvio
        self.execute_motion()

    def execute_motion(self):
        T0 = self.robot.fkine(self.q_start)

        T_goal = SE3(self.goal_position)

        q_goal, *_ = self.robot.ik_LM(T_goal, q0=self.q_start)

        print(f"Configurazione finale: {q_goal}")
        self.send_trajectory([q_goal])
        


    def send_trajectory(self, q_traj):
        self.torso_client.wait_for_server()
        self.arm_client.wait_for_server()

        q = q_traj[0]  # c’è un solo punto

        # --- Traiettoria torso ---
        torso_goal = FollowJointTrajectory.Goal()
        torso_goal.trajectory.joint_names = ['torso_lift_joint']

        torso_point = JointTrajectoryPoint()
        torso_point.positions = [q[0]]
        torso_point.time_from_start = Duration(sec=40)
        torso_goal.trajectory.points = [torso_point]

        # --- Traiettoria braccio ---
        arm_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names = [
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint',
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]

        arm_point = JointTrajectoryPoint()
        arm_point.positions = q[1:].tolist()
        arm_point.time_from_start = Duration(sec=5)
        arm_goal.trajectory.points = [arm_point]

        # Invia entrambi
        self.torso_client.send_goal_async(torso_goal)
        self.arm_client.send_goal_async(arm_goal)
        self.get_logger().info("Configurazione finale inviata.")


def main(args=None):
    rclpy.init(args=args)
    node = MoveToFixedGoal()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
