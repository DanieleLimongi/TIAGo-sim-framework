import numpy as np
from spatialmath import SE3
from spatialmath.base import trnorm
from scipy.spatial.transform import Rotation as R
from roboticstoolbox import ERobot
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
from builtin_interfaces.msg import Duration
from tiago_custom_interfaces.srv import ExecutePickPlaceTask
from std_msgs.msg import Float64MultiArray
from std_srvs.srv import Trigger



def build_T_goal(pos: np.ndarray, offset: dict, side: str = 'left') -> SE3:
    pos = np.asarray(pos)
    pos[2] += offset['height']
    pos[1] += offset['side']
    assert pos.shape == (3,), f"pos deve essere un vettore 3D, ho {pos.shape}"

    R_BASE = np.array([
        [-1.99960008e-02,  1.99960008e-02, -9.99600080e-01],
        [ 9.99800040e-01,  1.99960008e-04, -1.99960008e-02],
        [-1.99960008e-04, -9.99800040e-01, -1.99960008e-02]
    ])
    R_Y_180 = R.from_euler('y', 180, degrees=True).as_matrix()

    R_goal = R_BASE @ R_Y_180 if side.lower() == 'right' else R_BASE
    T = np.eye(4)
    T[:3, :3] = R_goal
    T[:3,  3] = pos
    T_ortho = trnorm(T)

    return SE3(T_ortho)


class PickPlaceExecutor(Node):
    def __init__(self):
        super().__init__('pick_place_executor')

        self.arm_done = False
        self.torso_done = False
        self.motion_done = False


        self.offsets = {
            'cocacola': {'height': -0.07, 'side': -0.03},
            'pringles': {'height': 0.0, 'side': 0.0},
        }

        self.robot = ERobot.URDF('/home/rocco/Desktop/fondamenti_di_robotica/progetto/Tiago-Sim-Framework/tiago_private_ws/src/tiago_description/tiago_robot.urdf')
        self.current_q = None
        self.create_subscription(Float64MultiArray, '/joint_config_vector', self.q_vector_callback, 10)

        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory')
        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')
        self.torso_client.wait_for_server()
        self.arm_client.wait_for_server()

        self.srv = self.create_service(ExecutePickPlaceTask, '/tiago_pick_place/execute_task', self.service_callback)

    def q_vector_callback(self, msg: Float64MultiArray):
        self.current_q = np.array(msg.data)

    def service_callback(self, request, response):
        obj = request.object_name
        self.get_logger().info(f"[service_callback] Ricevuta richiesta per oggetto: {obj}")

        pick_pos = np.array([
            request.pick_pose.pose.position.x,
            request.pick_pose.pose.position.y,
            request.pick_pose.pose.position.z
        ])
        place_pos = np.array([
            request.place_pose.pose.position.x,
            request.place_pose.pose.position.y,
            request.place_pose.pose.position.z
        ])

        self.get_logger().info(f"[service_callback] Pick pos: {pick_pos}, Place pos: {place_pos}")
        offset = self.offsets.get(obj, {'height': 0.0, 'side': 0.0})
        self.get_logger().info(f"[service_callback] Offset usato: {offset}")

        if self.current_q is None:
            self.get_logger().error("[service_callback] ERRORE: self.current_q è None. Attendi /joint_config_vector.")
            response.success = False
            return response

        try:
            self.get_logger().info("[service_callback] Inizio esecuzione PICK")
            self.execute_pick(pick_pos, offset, side='left')

            # TODO: gestire gripper (chiudi)

            self.get_logger().info("[service_callback] Inizio esecuzione PLACE")
            self.execute_place(place_pos, offset, side='right')

            # TODO: gestire gripper (apri)

            response.success = True
        except Exception as e:
            self.get_logger().error(f"Errore nel task: {e}")
            response.success = False

        return response

    def execute_pick(self, pick_pos: np.ndarray, offset: dict, side: str = 'left'):
        self.get_logger().info(f"[execute_pick] current_q: {self.current_q}")
        T_goal = build_T_goal(pick_pos, offset, side)
        self.get_logger().info(f"[execute_pick] T_goal costruito: \n{T_goal.A}")

        # Costruzione T_mid
        T_mid_matrix = T_goal.A.copy()
        T_mid_matrix[1, 3] -= 0.2  # Trasla lungo y di -0.2
        T_mid = SE3(T_mid_matrix)

        # Inversa cinematica per T_mid
        ik_mid = self.robot.ikine_LM(T_mid, q0=self.current_q, joint_limits=True)
        if not ik_mid.success:
            raise RuntimeError("IK fallita per T_mid")

        q_mid = ik_mid.q

        # Inversa cinematica per T_goal
        ik_goal = self.robot.ikine_LM(T_goal, q0=q_mid, joint_limits=True)
        if not ik_goal.success:
            raise RuntimeError("IK fallita per T_goal (pick)")

        q_goal = ik_goal.q

        # Costruzione traiettorie e concatenazione
        q_traj_mid = np.linspace(self.current_q, q_mid, num=30)
        q_traj_goal = np.linspace(q_mid, q_goal, num=30)
        q_traj = np.concatenate((q_traj_mid, q_traj_goal))

        self.send_trajectory(q_traj)


    def execute_place(self, place_pos: np.ndarray, offset: dict, side: str = 'right'):
        self.get_logger().info(f"[execute_place] current_q: {self.current_q}")
        T_goal = build_T_goal(place_pos, offset, side)
        self.get_logger().info(f"[execute_place] T_goal costruito: \n{T_goal.A}")

        T_up = self.robot.fkine(self.current_q).A.copy()
        T_up[2, 3] += 0.20
        T_up_goal = SE3(T_up)

        ik_up = self.robot.ikine_LM(T_up_goal, q0=self.current_q, joint_limits=True)
        if not ik_up.success:
            raise RuntimeError("IK fallita per alzata verticale")
        q_up = ik_up.q

        T_mid = T_goal.A.copy()
        T_mid[2, 3] += 0.20
        T_mid_goal = SE3(T_mid)

        ik_mid = self.robot.ikine_LM(T_mid_goal, q0=q_up, joint_limits=True)
        if not ik_mid.success:
            raise RuntimeError("IK fallita per traslazione XY")
        q_mid = ik_mid.q

        ik_down = self.robot.ikine_LM(T_goal, q0=q_mid, joint_limits=True)
        if not ik_down.success:
            raise RuntimeError("IK fallita per discesa")
        q_down = ik_down.q

        q_traj_up = np.linspace(self.current_q, q_up, num=20)
        q_traj_mid = np.linspace(q_up, q_mid, num=20)
        q_traj_down = np.linspace(q_mid, q_down, num=20)
        q_traj = np.concatenate((q_traj_up, q_traj_mid, q_traj_down))

        self.send_trajectory(q_traj)

    def send_trajectory(self, q_traj: np.ndarray):
        self.get_logger().info(f"[send_trajectory] Inviando traiettoria con {len(q_traj)} punti")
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

        self.arm_done = False
        self.torso_done = False
        self.motion_done = False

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
            self.get_logger().info('Movimento complessivo finito!')
            self.motion_done = True
            self.arm_done = False
            self.torso_done = False

    def handle_pick_place_status(self, request, response):
        if self.motion_done:
            response.success = True
            response.message = "Task pick-place completato"
            self.motion_done = False  # reset per task successivi
        else:
            response.success = False
            response.message = "Movimento non ancora completato"
        return response



def main(args=None):
    rclpy.init(args=args)
    node = PickPlaceExecutor()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
