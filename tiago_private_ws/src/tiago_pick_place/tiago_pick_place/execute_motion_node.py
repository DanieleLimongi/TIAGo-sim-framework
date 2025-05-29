import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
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
        self.get_logger().info("Server disponibili, eseguo traiettoria nello spazio dei giunti.")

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
            R_mod = Rot.from_euler('y', 180, degrees=True).as_matrix()
        elif side == 'front':
            R_mod = Rot.from_euler('y', 90, degrees=True).as_matrix()
        elif side == 'oblique':
            R_mod = Rot.from_euler('y', 45, degrees=True).as_matrix()
        else:
            R_mod = np.eye(3)
        R_goal = R_BASE @ R_mod
        T = np.eye(4)
        T[:3, :3] = R_goal
        T[:3, 3] = pos
        return SE3(trnorm(T))

    def execute_joint_trajectory(self):
        # 1) Definizione dei target cartesiani
        posizioni = [
            (np.array([0.6,  0.10, 0.72]), 'left'),
            (np.array([0.6,  0.10, 0.90]), 'left'),
            (np.array([0.6, -0.25, 0.90]), 'front'),
            (np.array([0.61,-0.25, 0.72]), 'front')
        ]
        T_list = [self.build_T_goal(p, s) for p, s in posizioni]

        # 2) IK per ciascuna delle 4 pose principali
        last_q = [0.35, 0.07, 0.1, -3.1, 1.36, 2.05, 0.01, -0.05]
        q_list = []

        for i, T in enumerate(T_list):
            candidates = []

            # 10 tentativi di IK con diversi seed
            for trial in range(50):
                # prova con Gauss-Newton
                if last_q is None:
                    sol = self.robot.ikine_GN(T, joint_limits=True, pinv=True, seed=trial)
                else:
                    sol = self.robot.ikine_GN(T, q0=last_q, joint_limits=True, pinv=True, seed=trial)

                # fallback a Levenberg-Marquardt se GN non converge
                if not sol.success:
                    if last_q is None:
                        sol = self.robot.ikine_LM(T, joint_limits=True, seed=trial)
                    else:
                        sol = self.robot.ikine_LM(T, q0=last_q, joint_limits=True, seed=trial)

                # se ha successo, aggiungilo ai candidati
                if sol.success:
                    candidates.append(sol.q)

            if not candidates:
                raise RuntimeError(f"[!] IK fallita per T{i+1} in tutti e 10 i tentativi")

            # scegli il candidato più vicino a last_q (o, al primo punto, quello di norma più piccola)
            best_q = None
            best_dist = np.inf
            for q in candidates:
                if last_q is None:
                    dist = np.linalg.norm(q)   # per T1, vicino a zero
                else:
                    dist = np.linalg.norm(q - last_q)
                if dist < best_dist:
                    best_dist = dist
                    best_q = q

            # salva la soluzione selezionata
            q_list.append(best_q)
            last_q = best_q

        # 3) Interpolazione nello spazio dei giunti (linear blend) con N=50
        N = 200
        q_traj = []
        for q_start, q_goal in zip(q_list[:-1], q_list[1:]):
            segment = np.linspace(q_start, q_goal, N)
            q_traj.append(segment)
        q_traj = np.vstack(q_traj)  # shape: (3*(N), n_joints)

        # 4) Costruzione dei messaggi ROS e invio
        arm_goal = FollowJointTrajectory.Goal()
        torso_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names = [
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint',
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]
        torso_goal.trajectory.joint_names = ['torso_lift_joint']

        time_from_start = 0.0
        dt = 0.1  # intervallo temporale tra i punti

        for q in q_traj:
            arm_point = JointTrajectoryPoint()
            torso_point = JointTrajectoryPoint()

            # q[0] → torso, q[1:] → braccio
            torso_point.positions = [q[0]]
            arm_point.positions = q[1:].tolist()

            time_from_start += dt
            sec = int(time_from_start)
            nsec = int((time_from_start - sec) * 1e9)
            arm_point.time_from_start.sec = sec
            arm_point.time_from_start.nanosec = nsec
            torso_point.time_from_start.sec = sec
            torso_point.time_from_start.nanosec = nsec

            arm_goal.trajectory.points.append(arm_point)
            torso_goal.trajectory.points.append(torso_point)

        self.arm_client.send_goal_async(arm_goal)
        self.torso_client.send_goal_async(torso_goal)
        self.get_logger().info("Traiettoria nello spazio dei giunti inviata con successo.")

def main(args=None):
    rclpy.init(args=args)
    node = ExecuteMotion()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
