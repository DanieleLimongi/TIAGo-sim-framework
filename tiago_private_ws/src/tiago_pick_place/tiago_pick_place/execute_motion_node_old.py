import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
import numpy as np
from roboticstoolbox import ERobot
from spatialmath import SE3
from spatialmath.base import trnorm
from scipy.spatial.transform import Rotation as Rot

class ExecuteMotion(Node):
    def __init__(self):
        super().__init__('execute_motion')
        self.robot = ERobot.URDF('/home/rocco/Desktop/fondamenti_di_robotica/test/tiago_robot.urdf')
        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')
        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory')

        self.arm_client.wait_for_server()
        self.torso_client.wait_for_server()
        self.get_logger().info("Server disponibili, eseguo traiettoria completa.")

        self.execute_joint_trajectory()

    def build_T_goal(self, pos, side='left'):
        pos = np.asarray(pos)
        R_BASE = np.array([
            [-1.99960008e-02,  1.99960008e-02, -9.99600080e-01],
            [ 9.99800040e-01,  1.99960008e-04, -1.99960008e-02],
            [-1.99960008e-04, -9.99800040e-01, -1.99960008e-02]
        ])
        side = side.lower()
        if side == 'right':
            R_mod = Rot.from_euler('y', 179, degrees=True).as_matrix()
        elif side == 'front':
            R_mod = Rot.from_euler('y', 89, degrees=True).as_matrix()
        elif side == 'oblique':
            R_mod = Rot.from_euler('y', 44, degrees=True).as_matrix()
        else:
            R_mod = np.eye(3)
        R_goal = R_BASE @ R_mod
        T = np.eye(4)
        T[:3, :3] = R_goal
        T[:3, 3] = pos
        return SE3(trnorm(T))

    def execute_joint_trajectory(self):
        posizioni = [
            (np.array([0.6,  0.10, 0.72]), 'left'),
            (np.array([0.6,  0.10, 0.90]),   'left'),
            (np.array([0.6, -0.25, 0.90]), 'front'),
            (np.array([0.61, -0.25, 0.72]), 'front')
        ]
        T_list = [self.build_T_goal(pos, side) for pos, side in posizioni]

        # IK per ogni trasformazione
        q_list = []
        last_q = None
        for i, T in enumerate(T_list):
            if last_q is not None:
                sol = self.robot.ikine_GN(T, q0=last_q, joint_limits=True, pinv=True)
            else:
                sol = self.robot.ikine_GN(T, joint_limits=True, pinv=True)
            if not sol.success:
                sol = self.robot.ikine_LM(T, q0=last_q, joint_limits=True)
            if not sol.success:
                self.get_logger().error(f"[!] IK fallita per T{i+1}")
                return
            q_list.append(sol.q)
            last_q = sol.q

        self.get_logger().info(f"Ci sono {len(q_list)} configurazioni joint calcolate.")
        # Controllo gli tutti gli elementi delle q in q_list tra di loro, tale da vedere se uno stesso elemento di due q consecutive variano di 3.14, se si, nella seconda q metto lo stesso valore della prima q
        tolleranza = 0.01  # o un altro valore piccolo a seconda della precisione desiderata
        for i in range(len(q_list) - 1):
            for j in range(len(q_list[i])):
                diff = abs(q_list[i][j] - q_list[i + 1][j])
                if abs(diff - 3.14) < tolleranza:
                    self.get_logger().info(f"Elemento {j} di q{i+1} e q{i+2} differiscono di ~3.14, impostato a {q_list[i][j]}")
                    q_list[i + 1][j] = q_list[i][j]


        # Interpolazione nel joint space
        N = 5
        q_traj = []
        for q_start, q_goal in zip(q_list[:-1], q_list[1:]):
            q_segment = np.linspace(q_start, q_goal, N)
            q_traj.append(q_segment)
        q_traj = np.vstack(q_traj)

        # Costruzione messaggi ROS
        arm_goal = FollowJointTrajectory.Goal()
        torso_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names = [
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint',
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]
        torso_goal.trajectory.joint_names = ['torso_lift_joint']

        time = 0.0
        for q in q_traj:
            arm_point = JointTrajectoryPoint()
            torso_point = JointTrajectoryPoint()

            arm_point.positions = q[1:].tolist()
            torso_point.positions = [q[0]]

            time += 0.2
            arm_point.time_from_start.sec = int(time)
            arm_point.time_from_start.nanosec = int((time % 1) * 1e9)
            torso_point.time_from_start = arm_point.time_from_start

            arm_goal.trajectory.points.append(arm_point)
            torso_goal.trajectory.points.append(torso_point)

        self.arm_client.send_goal_async(arm_goal)
        self.torso_client.send_goal_async(torso_goal)
        self.get_logger().info("Nuova traiettoria obliqua inviata con successo.")

def main(args=None):
    rclpy.init(args=args)
    node = ExecuteMotion()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
