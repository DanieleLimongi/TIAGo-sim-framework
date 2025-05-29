import time
import numpy as np
import asyncio
from spatialmath import SE3
from spatialmath.base import trnorm
from scipy.spatial.transform import Rotation as Rot
from roboticstoolbox import ERobot

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from rclpy.executors import MultiThreadedExecutor
from rclpy.callback_groups import ReentrantCallbackGroup

from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
from builtin_interfaces.msg import Duration
from tiago_custom_interfaces.srv import ExecutePickPlaceTask
from std_msgs.msg import Float64MultiArray
from trajectory_msgs.msg import JointTrajectoryPoint
from builtin_interfaces.msg import Duration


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


class PickPlaceExecutor(Node):
    def __init__(self):
        super().__init__('pick_place_executor')

        self.offsets = {
            'cocacola': {'height': -0.07, 'side': -0.03},
            'pringles': {'height': 0.0, 'side': 0.0},
        }

        self.cb_group = ReentrantCallbackGroup()

        self.robot = ERobot.URDF('/home/rocco/Desktop/fondamenti_di_robotica/progetto/Tiago-Sim-Framework/tiago_private_ws/src/tiago_description/tiago_robot.urdf')
        self.current_q = None
        self.create_subscription(Float64MultiArray, '/joint_config_vector', self.q_vector_callback, 10)

        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory', callback_group=self.cb_group)
        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory', callback_group=self.cb_group)
        self.gripper_client = ActionClient(self, FollowJointTrajectory, '/gripper_controller/follow_joint_trajectory', callback_group=self.cb_group)

        self.torso_client.wait_for_server()
        self.arm_client.wait_for_server()
        self.gripper_client.wait_for_server()

        self.srv = self.create_service(ExecutePickPlaceTask, '/tiago_pick_place/execute_task', self.service_callback, callback_group=self.cb_group)

    def q_vector_callback(self, msg: Float64MultiArray):
        self.current_q = np.array(msg.data)

    def service_callback(self, request, response):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        result = loop.run_until_complete(self.execute_task(request))
        response.success = result
        return response
    
    async def close_gripper(self):
        pass

    async def open_gripper(self):
        pass

    async def execute_task(self, request):
        try:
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
            offset = self.offsets.get(request.object_name, {'height': 0.0, 'side': 0.0})

            await self.execute_pick(pick_pos, offset, 'left')
            self.get_logger().info(f"[{request.object_name}] Pick eseguito con successo.")
            self.get_logger().info(f"[{request.object_name}] Afferro la {request.object_name}.")
            time.sleep(1) 
            await self.close_gripper()

            
            # LASCIA L'OGGETTO NELLA POSIZIONE DI PLACE
            # RITORNA IN POSIZIONE INIZIALE
            await self.execute_place(place_pos, offset, 'front')
            await self.open_gripper()
        
            return True
        except Exception as e:
            self.get_logger().error(f"Errore: {e}")
            return False

    async def execute_pick(self, pick_pos, offset, side):
        T_goal = build_T_goal(pick_pos, offset, side)
        T_mid_matrix = T_goal.A.copy()
        T_mid_matrix[1, 3] -= 0.2
        T_mid = SE3(T_mid_matrix)

        ik_mid = self.robot.ikine_LM(T_mid, q0=self.current_q, joint_limits=True)
        if not ik_mid.success:
            raise RuntimeError("IK fallita per T_mid")
        q_mid = ik_mid.q

        ik_goal = self.robot.ikine_LM(T_goal, q0=q_mid, joint_limits=True)
        if not ik_goal.success:
            raise RuntimeError("IK fallita per T_goal")
        q_goal = ik_goal.q

        q_traj = np.concatenate([
            np.linspace(self.current_q, q_mid, 30),
            np.linspace(q_mid, q_goal, 30)
        ])
        await self.send_trajectory(q_traj)

    async def execute_place(self, place_pos, offset, side):
        T_goal = build_T_goal(place_pos, offset, side)

        T_up = self.robot.fkine(self.current_q).A.copy()
        T_up[2, 3] += 0.2
        T_up_goal = SE3(T_up)

        ik_up = self.robot.ikine_LM(T_up_goal, q0=self.current_q, joint_limits=True)
        if not ik_up.success:
            raise RuntimeError("IK fallita per alzata verticale")
        q_up = ik_up.q

        T_mid = T_goal.A.copy()
        T_mid[2, 3] += 0.2
        T_mid_goal = SE3(T_mid)

        ik_mid = self.robot.ikine_LM(T_mid_goal, q0=q_up, joint_limits=True)
        if not ik_mid.success:
            raise RuntimeError("IK fallita per traslazione XY")
        q_mid = ik_mid.q

        ik_down = self.robot.ikine_LM(T_goal, q0=q_mid, joint_limits=True)
        if not ik_down.success:
            raise RuntimeError("IK fallita per discesa")
        q_down = ik_down.q

        q_traj = np.concatenate([
            np.linspace(self.current_q, q_up, 20),
            np.linspace(q_up, q_mid, 20),
            np.linspace(q_mid, q_down, 20)
        ])
        await self.send_trajectory(q_traj)

    async def send_trajectory(self, q_traj: np.ndarray):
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

        arm_future = self.arm_client.send_goal_async(arm_goal)
        torso_future = self.torso_client.send_goal_async(torso_goal)

        arm_handle = await arm_future
        torso_handle = await torso_future

        if not arm_handle.accepted or not torso_handle.accepted:
            raise RuntimeError("Goal non accettato da uno dei client")

        arm_result_future = arm_handle.get_result_async()
        torso_result_future = torso_handle.get_result_async()

        await asyncio.gather(
            arm_result_future,
            torso_result_future
        )
        self.get_logger().info("Traiettoria completata con successo.")


def main(args=None):
    rclpy.init(args=args)
    node = PickPlaceExecutor()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    executor.spin()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
