#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from rclpy.qos import qos_profile_sensor_data

from sensor_msgs.msg import JointState
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from builtin_interfaces.msg import Duration

import numpy as np
from spatialmath import SE3
from roboticstoolbox import ERobot
from scipy.spatial.transform import Rotation as SciRot

# ------------------------ PARAMETRI FISSI ------------------------
DZ        = -0.14              # offset globale z (−14 cm)
N1, N2    = 25, 25             # punti per start→mid e mid→goal
TIME_TRJ  = 4.0                # durata totale traiettoria (s)
# -----------------------------------------------------------------

class TiagoTrajNode(Node):
    def __init__(self):
        super().__init__('tiago_joint_traj')

        # 1) modello cinematico (solo per IK)
        self.robot       = ERobot.URDF('/home/rocco/Desktop/fondamenti_di_robotica/test/tiago_robot.urdf')
        self.joint_names = self.robot.qnames
        self.nj          = len(self.joint_names)

        # 2) subscriber per conoscere q_start
        self.q_current = None
        self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_state_cb,
            qos_profile_sensor_data
        )

        # 3) action client
        self.client = ActionClient(
            self, FollowJointTrajectory,
            '/arm_controller/follow_joint_trajectory'
        )

        # 4) timer – quando q_start è noto genera e manda la traiettoria
        self.timer = self.create_timer(0.2, self.try_execute)

        # ----------  costruiamo una sola volta il target cartesiano ----------
        #  (identico al tuo “secondo” script: rotazioni + offset)
        pos_marker  = np.array([0.60, 0.10, 0.79 + DZ])
        quat_marker = [0.01, 0.00, -1.00, 0.01]        # x y z w
        R_marker    = SciRot.from_quat(quat_marker).as_matrix()

        T_raw  = SE3(R_marker)
        T_raw.t = pos_marker

        # rotazione +90° y, −90° z
        self.T_goal = T_raw * SE3.Ry(np.deg2rad(90)) * SE3.Rz(np.deg2rad(-90))

        # posa intermedia, stessa orientazione ma 5 cm indietro su y
        pos_mid = np.array([0.60, 0.05, 0.79 + DZ])
        T_raw_mid = SE3(R_marker)
        T_raw_mid.t = pos_mid
        self.T_mid  = T_raw_mid * SE3.Ry(np.deg2rad(90)) * SE3.Rz(np.deg2rad(-90))

    # ------------------------------------------------------------------
    def joint_state_cb(self, msg: JointState):
        try:
            idx = [msg.name.index(n) for n in self.joint_names]
            self.q_current = np.array([msg.position[i] for i in idx])
        except ValueError:
            # non ha ancora tutti gli 8 joint → aspetta il prossimo msg
            pass

    # ------------------------------------------------------------------
    def try_execute(self):
        if self.q_current is None:
            return         # non sappiamo ancora la posizione iniziale

        self.timer.cancel()   # eseguiamo una volta sola

        q_start = self.q_current

        # ------- IK per T_mid e T_goal (come nel secondo script) -----
        ik_mid  = self.robot.ikine_LM(self.T_mid,  q0=q_start,   joint_limits=True)
        ik_goal = self.robot.ikine_LM(self.T_goal, q0=ik_mid.q,  joint_limits=True)

        if not ik_mid.success or not ik_goal.success:
            self.get_logger().error('IK fallita – cancello comando')
            return

        q_mid, q_goal = ik_mid.q, ik_goal.q

        # ------- traiettoria in spazio-giunti ------------------------
        q_traj1 = np.linspace(q_start, q_mid,  N1, axis=0)
        q_traj2 = np.linspace(q_mid,   q_goal, N2, axis=0)[1:]
        q_traj  = np.vstack([q_traj1, q_traj2])

        # ------- prepara il messaggio FollowJointTrajectory ----------
        traj_msg = JointTrajectory()
        traj_msg.joint_names = self.joint_names

        t_vec = np.linspace(0.0, TIME_TRJ, q_traj.shape[0])
        for q, t in zip(q_traj, t_vec):
            pt = JointTrajectoryPoint()
            pt.positions = q.tolist()
            pt.time_from_start = Duration(sec=float(t))
            traj_msg.points.append(pt)

        goal = FollowJointTrajectory.Goal(trajectory=traj_msg)

        self.client.wait_for_server()
        self.client.send_goal_async(goal)
        self.get_logger().info('Traiettoria joint-space inviata al braccio.')

# ----------------------------------------------------------------------
def main():
    rclpy.init()
    node = TiagoTrajNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()