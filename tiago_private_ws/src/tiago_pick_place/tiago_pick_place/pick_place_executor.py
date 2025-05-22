import rclpy
from rclpy.node import Node
from tiago_custom_interfaces.srv import ExecutePickPlaceTask
from std_msgs.msg import Float64MultiArray
from rclpy.executors import Future
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
from builtin_interfaces.msg import Duration
import numpy as np
from scipy.spatial.transform import Rotation as R
from roboticstoolbox import ERobot
from spatialmath import SE3

class PickPlaceExecutor(Node):
    def __init__(self):
        super().__init__('pick_place_executor')

        # Carica URDF e stato giunti
        self.robot = ERobot.URDF('/home/rocco/Desktop/fondamenti_di_robotica/progetto/Tiago-Sim-Framework/tiago_private_ws/src/tiago_description/tiago_robot.urdf')
        self.current_q = None
        self.create_subscription(Float64MultiArray, '/joint_config_vector',self.q_vector_callback, 10)

        # Action clients
        self.torso_client = ActionClient(self, FollowJointTrajectory,'/torso_controller/follow_joint_trajectory')
        self.arm_client   = ActionClient(self, FollowJointTrajectory,'/arm_controller/follow_joint_trajectory')
        self.torso_client.wait_for_server()
        self.arm_client.wait_for_server()

        # Service server
        self.srv = self.create_service(ExecutePickPlaceTask,'/tiago_pick_place/execute_task',self.execute_callback)

    def q_vector_callback(self, msg: Float64MultiArray):
        self.current_q = np.array(msg.data)

    def execute_callback(self, request, response):
        # 1) verifica stato giunti
        if self.current_q is None:
            response.success = False
            response.message = 'Nessuna configurazione giunti disponibile'
            return response

        q_start = self.current_q
        T_start = self.robot.fkine(q_start)

        # 2) costruisci T_goal da request.pick_pose
        pick = request.pick_pose
        pos = np.array([pick.pose.position.x,
                        pick.pose.position.y,
                        pick.pose.position.z])
        quat = [pick.pose.orientation.x,
                pick.pose.orientation.y,
                pick.pose.orientation.z,
                pick.pose.orientation.w]
        R_mat = R.from_quat(quat).as_matrix()
        T_raw = np.eye(4)
        T_raw[:3,:3] = R_mat
        T_raw[:3, 3] = pos

        # orientamenti gripper
        rot1 = R.from_euler('y', 90, degrees=True).as_matrix()
        T1 = T_raw.copy(); T1[:3,:3] @= rot1
        rot2 = R.from_euler('z', -90, degrees=True).as_matrix()
        T2 = T1.copy(); T2[:3,:3] @= rot2
        T_goal = SE3(T2)

        # 3) IK
        ik = self.robot.ikine_LM(T_goal, q0=q_start, joint_limits=True)
        if not ik.success:
            response.success = False
            response.message = 'IK fallita'
            return response
        q_goal = ik.q

        # 4) genera traiettoria
        N = 50
        q_traj = np.linspace(q_start, q_goal, N)

        # 5) invia ai controller
        self.send_trajectory(q_traj)

        # — qui inserirai grasp e fase di place usando request.place_pose —

        response.success = True
        response.message = 'Prima parte (pick) inviata'
        return response

    def send_trajectory(self, q_traj: np.ndarray):
        # torso
        torso_pos = float(q_traj[-1, 0])
        tg = FollowJointTrajectory.Goal()
        tg.trajectory.joint_names = ['torso_lift_joint']
        pt = JointTrajectoryPoint()
        pt.positions = [torso_pos]
        pt.time_from_start = Duration(sec=10)
        tg.trajectory.points = [pt]
        self.torso_client.send_goal_async(tg)

        # braccio
        arm_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names = [
            'arm_1_joint','arm_2_joint','arm_3_joint',
            'arm_4_joint','arm_5_joint','arm_6_joint','arm_7_joint'
        ]
        pa = JointTrajectoryPoint()
        pa.positions = q_traj[-1,1:].tolist()
        pa.time_from_start = Duration(sec=10)
        arm_goal.trajectory.points = [pa]
        self.arm_client.send_goal_async(arm_goal)

def main(args=None):
    rclpy.init(args=args)
    node = PickPlaceExecutor()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()