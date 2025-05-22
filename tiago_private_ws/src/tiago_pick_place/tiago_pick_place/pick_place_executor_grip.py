#!/usr/bin/env python3
import rclpy, numpy as np
from rclpy.node import Node
from rclpy.qos  import qos_profile_sensor_data
from rclpy.action import ActionClient
from sensor_msgs.msg import Float64MultiArray
from std_msgs.msg   import Header
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg  import JointTrajectoryPoint, JointTrajectory
from builtin_interfaces.msg import Duration
from tiago_custom_interfaces.srv import ExecutePickPlaceTask

from scipy.spatial.transform import Rotation as R
from roboticstoolbox import ERobot
from spatialmath import SE3

# ---- costanti gripper -------------------------------------------------
OPEN_POS  = 0.044          # dita completamente aperte  (m)
CLOSE_POS = 0.033          # presa lattina              (m)
GRIP_TIME = 2.0            # s

# ---- costanti movimento braccio --------------------------------------
MOVE_TIME = 8.0            # s
N_STEPS   = 50             # campioni per linspace

class PickPlaceExecutor(Node):
    def __init__(self):
        super().__init__('pick_place_executor')

        # -------- URDF e stato giunti correnti -------------------------
        self.robot = ERobot.URDF(
            '/home/rocco/.../tiago_robot.urdf')       # <— path reale
        self.current_q = None
        self.create_subscription(Float64MultiArray,
                                 '/joint_config_vector',
                                 self.q_vector_cb,
                                 qos_profile_sensor_data)

        # -------- action client controller ----------------------------
        self.arm_client   = ActionClient(self, FollowJointTrajectory,
                                         '/arm_controller/follow_joint_trajectory')
        self.torso_client = ActionClient(self, FollowJointTrajectory,
                                         '/torso_controller/follow_joint_trajectory')
        self.grip_client  = ActionClient(self, FollowJointTrajectory,
                                         '/gripper_controller/follow_joint_trajectory')

        self.arm_client.wait_for_server()
        self.torso_client.wait_for_server()
        self.grip_client.wait_for_server()

        # -------- service server --------------------------------------
        self.create_service(ExecutePickPlaceTask,
                            '/tiago_pick_place/execute_task',
                            self.execute_cb)

        # -------- apertura iniziale del gripper -----------------------
        self.send_gripper_goal(OPEN_POS)
        self.get_logger().info('PickPlaceExecutor pronto (gripper aperto).')

    # ==================================================================
    # callback configurazione giunti
    def q_vector_cb(self, msg: Float64MultiArray):
        self.current_q = np.array(msg.data)

    # ==================================================================
    def execute_cb(self, req, resp):
        # 1) verifica stato giunti
        if self.current_q is None:
            resp.success = False
            resp.message = 'Configurazione giunti assente'
            return resp

        q_start = self.current_q

        # 2) SE3 dalle pose del servizio
        T_pick  = self.pose_to_T(req.pick_pose)
        T_place = self.pose_to_T(req.place_pose)

        # 3) IK pick
        ik_pick = self.robot.ikine_LM(T_pick, q0=q_start, joint_limits=True)
        if not ik_pick.success:
            resp.success = False; resp.message = 'IK pick fallita'; return resp
        q_pick = ik_pick.q

        # 4) IK place (inizializzato da q_pick)
        ik_place = self.robot.ikine_LM(T_place, q0=q_pick, joint_limits=True)
        if not ik_place.success:
            resp.success = False; resp.message = 'IK place fallita'; return resp
        q_place = ik_place.q

        # --------------- TRAIETTORIA start → pick ---------------------
        self.follow_trajectory(q_start, q_pick)

        # --------------- chiudi gripper  ------------------------------
        self.send_gripper_goal(CLOSE_POS)

        # --------------- TRAIETTORIA pick → place --------------------
        self.follow_trajectory(q_pick, q_place)

        # --------------- ri-apri gripper  -----------------------------
        self.send_gripper_goal(OPEN_POS)

        resp.success = True
        resp.message = 'Pick-and-place eseguito con successo'
        return resp

    # ==================================================================
    def pose_to_T(self, pose_stamped):
        p   = pose_stamped.pose.position
        quat = [pose_stamped.pose.orientation.x,
                pose_stamped.pose.orientation.y,
                pose_stamped.pose.orientation.z,
                pose_stamped.pose.orientation.w]
        R_mat = R.from_quat(quat).as_matrix()

        # orienta gripper (+90° Y, −90° Z) come nei tuoi script
        R_mat = R_mat @ R.from_euler('y',  90, degrees=True).as_matrix()
        R_mat = R_mat @ R.from_euler('z', -90, degrees=True).as_matrix()

        T = SE3(R_mat)
        T.t = [p.x, p.y, p.z]
        return T

    # ==================================================================
    def follow_trajectory(self, q_from, q_to):
        q_traj = np.linspace(q_from, q_to, N_STEPS)

        # torso (primo joint)
        tg = FollowJointTrajectory.Goal()
        tg.trajectory.joint_names = ['torso_lift_joint']
        pt = JointTrajectoryPoint(
            positions=[float(q_to[0])],
            time_from_start=Duration(sec=int(MOVE_TIME)))
        tg.trajectory.points = [pt]

        # braccio
        ag = FollowJointTrajectory.Goal()
        ag.trajectory.joint_names = [
            'arm_1_joint','arm_2_joint','arm_3_joint',
            'arm_4_joint','arm_5_joint','arm_6_joint','arm_7_joint']
        pa = JointTrajectoryPoint(
            positions=q_to[1:].tolist(),
            time_from_start=Duration(sec=int(MOVE_TIME)))
        ag.trajectory.points = [pa]

        fut_torso = self.torso_client.send_goal_async(tg)
        fut_arm   = self.arm_client.send_goal_async(ag)

        # attende che i due goal finiscano
        rclpy.spin_until_future_complete(self, fut_torso)
        rclpy.spin_until_future_complete(self, fut_arm)

    # ==================================================================
    def send_gripper_goal(self, pos: float):
        goal = FollowJointTrajectory.Goal()
        goal.trajectory.joint_names = [
            'gripper_left_finger_joint',
            'gripper_right_finger_joint']
        pt = JointTrajectoryPoint(
            positions=[pos, pos],
            time_from_start=Duration(sec=int(GRIP_TIME)))
        goal.trajectory.points = [pt]
        self.grip_client.send_goal_async(goal)

# ----------------------------------------------------------------------
def main():
    rclpy.init()
    node = PickPlaceExecutor()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()