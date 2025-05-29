# pick_place_executor.py

import time
import numpy as np
import asyncio
from spatialmath import SE3
from spatialmath.base import trnorm
from scipy.spatial.transform import Rotation as Rot
from roboticstoolbox import ERobot, ctraj

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from rclpy.executors import MultiThreadedExecutor
from rclpy.callback_groups import ReentrantCallbackGroup

from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
from builtin_interfaces.msg import Duration
from gazebo_ros_link_attacher.srv import Attach
from tiago_custom_interfaces.srv import ExecutePickPlaceTask
from std_msgs.msg import Float64MultiArray


def build_T_goal(pos, offset, side='left'):
    """
    Calcola la trasformazione SE3 di goal a partire da posizione,
    offset ({'height', 'side'}) e side in ['left','front','right','oblique'].
    """
    # matrice di rotazione base
    R_BASE = np.array([
        [-1.99960008e-02,  1.99960008e-02, -9.99600080e-01],
        [ 9.99800040e-01,  1.99960008e-04, -1.99960008e-02],
        [-1.99960008e-04, -9.99800040e-01, -1.99960008e-02]
    ])
    # applica offset verticale e laterale
    pos = np.asarray(pos).copy()
    pos[0] += offset['front']
    pos[1] += offset['side']
    pos[2] += offset['height']

    # rotazione aggiuntiva in base al side
    side = side.lower()
    if side == 'right':
        R_mod = Rot.from_euler('y', 180, degrees=True).as_matrix()
    elif side == 'front':
        R_mod = Rot.from_euler('y', 90,  degrees=True).as_matrix()
    elif side == 'oblique':
        R_mod = Rot.from_euler('y', 45,  degrees=True).as_matrix()
    else:
        R_mod = np.eye(3)

    R_goal = R_BASE @ R_mod
    T = np.eye(4)
    T[:3, :3] = R_goal
    T[:3, 3] = pos
    return SE3(trnorm(T))


class PickPlaceExecutor(Node):
    def __init__(self):
        super().__init__('pick_place_executor')

        # offset per ogni oggetto
        self.offsets = {
            'cocacola_pick': {'front': -0.01, 'side': -0.03, 'height': -0.07},
            'cocacola_place': {'front': -0.03, 'side': 0.00, 'height': 0.089999},
            'pringles_pick': {'front': -0.01, 'side': -0.03, 'height': -0.1},
            'pringles_place': {'front': -0.03, 'side': 0.00, 'height': 0.1465},
        }

        # modello robot
        self.robot = ERobot.URDF(
            '/home/rocco/Desktop/fondamenti_di_robotica/progetto/'
            'Tiago-Sim-Framework/tiago_private_ws/src/'
            'tiago_description/tiago_robot.urdf'
        )
        self.current_q = None
        self.create_subscription(
            Float64MultiArray,
            '/joint_config_vector',
            self.q_vector_callback,
            10
        )

        # callback group per azioni e servizi
        self.cb_group = ReentrantCallbackGroup()

        # action clients
        self.torso_client   = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory', callback_group=self.cb_group)
        self.arm_client     = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory',   callback_group=self.cb_group)
        self.gripper_client = ActionClient(self, FollowJointTrajectory, '/gripper_controller/follow_joint_trajectory', callback_group=self.cb_group)

        # service clients per attach/detach
        self.attach_srv = self.create_client(Attach, '/attach')
        self.detach_srv = self.create_client(Attach, '/detach')

        # attendi che server action e servizi siano pronti
        self.torso_client.wait_for_server()
        self.arm_client.wait_for_server()
        self.gripper_client.wait_for_server()
        self.attach_srv.wait_for_service()
        self.detach_srv.wait_for_service()

        # servizio pick-place
        self.srv = self.create_service(
            ExecutePickPlaceTask,
            '/tiago_pick_place/execute_task',
            self.service_callback,
            callback_group=self.cb_group
        )

    def q_vector_callback(self, msg: Float64MultiArray):
        self.current_q = np.array(msg.data)

    def service_callback(self, request, response):
        # esegui in un event loop dedicato
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        success = loop.run_until_complete(self.execute_task(request))
        response.success = success
        return response

    async def close_gripper(self, object_name: str):
        # 1) chiude fisicamente il gripper
        goal = FollowJointTrajectory.Goal()
        goal.trajectory.joint_names = [
            'gripper_left_finger_joint',
            'gripper_right_finger_joint'
        ]
        pt = JointTrajectoryPoint()
        pt.positions = [0.041, 0.041]
        pt.time_from_start = Duration(sec=2)
        goal.trajectory.points = [pt]

        handle = await self.gripper_client.send_goal_async(goal)
        if not handle.accepted:
            raise RuntimeError('Chiusura gripper rifiutata')
        await handle.get_result_async()
        self.get_logger().info('Gripper chiuso.')

        # 2) attacca l’oggetto in Gazebo
        req = Attach.Request()
        req.model_name_1 = 'tiago'
        req.link_name_1  = 'gripper_left_finger_link'
        req.model_name_2 = object_name
        req.link_name_2  = 'link'
        fut = self.attach_srv.call_async(req)
        await fut
        self.get_logger().info(f'Oggetto "{object_name}" attaccato.')

    async def open_gripper(self, object_name: str):
        # 1) apre il gripper
        goal = FollowJointTrajectory.Goal()
        goal.trajectory.joint_names = [
            'gripper_left_finger_joint',
            'gripper_right_finger_joint'
        ]
        pt = JointTrajectoryPoint()
        pt.positions = [0.044, 0.044]
        pt.time_from_start = Duration(sec=2)
        goal.trajectory.points = [pt]

        handle = await self.gripper_client.send_goal_async(goal)
        if not handle.accepted:
            raise RuntimeError('Apertura gripper rifiutata')
        await handle.get_result_async()
        self.get_logger().info('Gripper aperto.')

        # 2) stacca l’oggetto in Gazebo
        req = Attach.Request()
        req.model_name_1 = 'tiago'
        req.link_name_1  = 'gripper_left_finger_link'
        req.model_name_2 = object_name
        req.link_name_2  = 'link'
        fut = self.detach_srv.call_async(req)
        await fut
        self.get_logger().info(f'Oggetto "{object_name}" staccato.')

    async def execute_task(self, request):
        try:
            obj = request.object_name
            pick_pos  = [
                request.pick_pose.pose.position.x,
                request.pick_pose.pose.position.y,
                request.pick_pose.pose.position.z
            ]
            place_pos = [
                request.place_pose.pose.position.x,
                request.place_pose.pose.position.y,
                request.place_pose.pose.position.z
            ]
            offset_pick  = self.offsets.get(f'{obj}_pick',  {'front': 0.0, 'side': 0.0, 'height': 0.0})
            offset_place = self.offsets.get(f'{obj}_place', {'front': 0.0, 'side': 0.0, 'height': 0.0})

            # --- PICK ---
            await self.open_gripper(obj)
            await self.execute_pick(pick_pos, offset_pick, 'left')
            self.get_logger().info(f"[{obj}] Pick completato.")
            await asyncio.sleep(1.0)

            # chiude e attacca
            self.get_logger().info(f"[{obj}] Attacco l'oggetto.")
            await self.close_gripper(obj)

            # --- PLACE ---
            await self.execute_place(place_pos, offset_place, 'front')
            self.get_logger().info(f"[{obj}] Arrivato in posizione di place.")

            # apre e stacca
            self.get_logger().info(f"[{obj}] Rilascio l'oggetto.")
            await self.open_gripper(obj)

            # mi rimetto nella posizione iniziale
            self.get_logger().info(f"[{obj}] Task completato con successo. Rimetto il robot in posizione iniziale.")
            await self.go_back_to_initial_pose()
            self.get_logger().info(f"[{obj}] Robot tornato in posizione iniziale.")
            return True

        except Exception as e:
            self.get_logger().error(f"Errore in execute_task: {e}")
            return False

    async def execute_pick(self, pick_pos, offset, side):
        # 1. Costruzione delle pose cartesiane da seguire
        T_goal = build_T_goal(pick_pos, offset, side)

        # Punto intermedio a 20cm indietro lungo Y
        T_mid = T_goal.A.copy()
        T_mid[1, 3] -= 0.2
        T_mid = SE3(T_mid)

        T_list = [T_mid, T_goal]  # ordine da attuale → mid → goal

        # 2. Cinematica inversa iterativa con selezione migliore
        q_list = []
        last_q = self.current_q

        for i, T in enumerate(T_list):
            candidates = []

            for trial in range(50):
                sol = self.robot.ikine_GN(T, q0=last_q, joint_limits=True, pinv=True, seed=trial)
                if not sol.success:
                    sol = self.robot.ikine_LM(T, q0=last_q, joint_limits=True, seed=trial)

                if sol.success:
                    candidates.append(sol.q)

            if not candidates:
                raise RuntimeError(f"[!] IK fallita per punto {i+1} in execute_pick")

            best_q = min(candidates, key=lambda q: np.linalg.norm(q - last_q))
            q_list.append(best_q)
            last_q = best_q

        # 3. Interpolazione tra current_q, q_mid e q_goal
        N = 30
        q_traj = []
        for q_start, q_end in zip([self.current_q] + q_list[:-1], q_list):
            segment = np.linspace(q_start, q_end, N)
            q_traj.append(segment)
        q_traj = np.vstack(q_traj)

        # 4. Invio traiettoria
        await self.send_trajectory(q_traj)


    async def execute_place(self, place_pos, offset, side):
        # 1. Costruzione delle pose cartesiane da seguire
        T_goal = build_T_goal(place_pos, offset, side)

        T_up = self.robot.fkine(self.current_q).A.copy()
        T_up[2, 3] += 0.2
        T_up = SE3(T_up)

        T_mid = T_goal.A.copy()
        T_mid[2, 3] += 0.2
        T_mid = SE3(T_mid)

        # Interpolazione con ctraj per ottenere una posa intermedia tra T_up e T_mid
        T_interp = ctraj(T_up, T_mid, 3)[1]  # la posa a metà strada (indice 1 su 3)

        # Lista aggiornata delle pose da raggiungere
        T_list = [T_up, T_interp, T_mid, T_goal]

        # 2. Cinematica inversa iterativa come in execute_joint_trajectory
        q_list = []
        last_q = self.current_q

        for i, T in enumerate(T_list):
            candidates = []

            for trial in range((50)):
                sol = self.robot.ikine_GN(T, q0=last_q, joint_limits=True, pinv=True, seed=trial)
                if not sol.success:
                    sol = self.robot.ikine_LM(T, q0=last_q, joint_limits=True, seed=trial)

                if sol.success:
                    candidates.append(sol.q)

            if not candidates:
                raise RuntimeError(f"[!] IK fallita per punto {i+1} in tutti i tentativi")

            best_q = min(candidates, key=lambda q: np.linalg.norm(q - last_q))
            q_list.append(best_q)
            last_q = best_q

        # 3. Interpolazione lineare tra i punti
        N = 30  # punti per segmento
        q_traj = []
        for q_start, q_end in zip([self.current_q] + q_list[:-1], q_list):
            segment = np.linspace(q_start, q_end, N)
            q_traj.append(segment)
        q_traj = np.vstack(q_traj)

        # 4. Invio traiettoria
        await self.send_trajectory(q_traj)

    async def go_back_to_initial_pose(self):
        self.get_logger().info("Torno alla configurazione iniziale...")

        # Configurazione iniziale nota
        q_finale = np.array([0.35, 0.07, 0.1, -3.1, 1.36, 2.05, 0.01, -0.05])

        # Pose intermedia sollevata di 20cm dalla posizione corrente
        T_mid = self.robot.fkine(self.current_q).A.copy()
        T_mid[2, 3] += 0.20
        T_mid = SE3(T_mid)

        # Inversione cinematica con tentativi multipli
        candidates = []
        for trial in range(50):
            sol = self.robot.ikine_GN(T_mid, q0=self.current_q, joint_limits=True, pinv=True, seed=trial)
            if not sol.success:
                sol = self.robot.ikine_LM(T_mid, q0=self.current_q, joint_limits=True, seed=trial)
            if sol.success:
                candidates.append(sol.q)

        if not candidates:
            raise RuntimeError("IK fallita per waypoint intermedio in tutti i tentativi")

        # Scegli la configurazione più vicina alla corrente
        q_mid = min(candidates, key=lambda q: np.linalg.norm(q - self.current_q))

        # Costruisci la traiettoria: current → mid → final
        q_traj = np.vstack([
            np.linspace(self.current_q, q_mid, num=50),
            np.linspace(q_mid, q_finale, num=50)
        ])

        await self.send_trajectory(q_traj)



    async def send_trajectory(self, q_traj: np.ndarray):
        # prepara i goal
        arm_goal   = FollowJointTrajectory.Goal()
        torso_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names   = [
            'arm_1_joint','arm_2_joint','arm_3_joint',
            'arm_4_joint','arm_5_joint','arm_6_joint','arm_7_joint'
        ]
        torso_goal.trajectory.joint_names = ['torso_lift_joint']

        # costruisci punti
        t = 0.0
        for q in q_traj:
            t += 0.1
            sec  = int(t)
            nsec = int((t - sec)*1e9)

            pt_arm   = JointTrajectoryPoint(positions=q[1:].tolist(),
                                            time_from_start=Duration(sec=sec,nanosec=nsec))
            pt_torso = JointTrajectoryPoint(positions=[q[0]],
                                            time_from_start=Duration(sec=sec,nanosec=nsec))

            arm_goal.trajectory.points.append(pt_arm)
            torso_goal.trajectory.points.append(pt_torso)

        # invia e attendi
        arm_handle   = await self.arm_client.send_goal_async(arm_goal)
        torso_handle = await self.torso_client.send_goal_async(torso_goal)
        if not arm_handle.accepted or not torso_handle.accepted:
            raise RuntimeError("Goal non accettato da uno dei client")
        await asyncio.gather(
            arm_handle.get_result_async(),
            torso_handle.get_result_async()
        )
        self.get_logger().info("Traiettoria completata.")

def main(args=None):
    rclpy.init(args=args)
    node = PickPlaceExecutor()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    executor.spin()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
