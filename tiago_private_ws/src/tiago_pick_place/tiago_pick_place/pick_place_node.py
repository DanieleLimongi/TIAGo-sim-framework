import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
from builtin_interfaces.msg import Duration
from geometry_msgs.msg import PoseStamped
from tiago_custom_interfaces.srv import ExecutePickPlaceTask

from spatialmath import SE3
import roboticstoolbox as rtb
import numpy as np
import asyncio


class PickPlaceNode(Node):
    def __init__(self):
        super().__init__('pick_place_node')

        # --- Sottoscrizioni ai marker ---
        self.poses = {
            'pringles': None,
            'cocacola': None,
            'place_pringles': None,
            'place_cocacola': None
        }

        self.create_subscription(PoseStamped, '/aruco_marker/numero_1',
                                 lambda msg: self.poses.update({'pringles': msg}), 10)
        self.create_subscription(PoseStamped, '/aruco_marker/numero_2',
                                 lambda msg: self.poses.update({'cocacola': msg}), 10)
        self.create_subscription(PoseStamped, '/aruco_marker/numero_3',
                                 lambda msg: self.poses.update({'place_pringles': msg}), 10)
        self.create_subscription(PoseStamped, '/aruco_marker/numero_4',
                                 lambda msg: self.poses.update({'place_cocacola': msg}), 10)

        # --- Service ---
        self.service = self.create_service(
            ExecutePickPlaceTask,
            '/tiago_pick_place/execute_task',
            self.execute_callback
        )

        # --- Robot model ---
        self.robot = rtb.ERobot.URDF('/home/rocco/Desktop/fondamenti_di_robotica/progetto/Tiago-Sim-Framework/tiago_private_ws/src/tiago_description/tiago_robot.urdf')

        # --- Action client ---
        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')
        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory')
        self.arm_client.wait_for_server()
        self.torso_client.wait_for_server()

        self.get_logger().info("PickPlaceNode pronto.")

    def extract_pose(self, pose_msg: PoseStamped):
        p = pose_msg.pose.position
        return SE3(p.x, p.y, p.z)

    def compute_ik(self, T: SE3):
        ik = self.robot.ikine_LMS(T)
        if not ik.success:
            raise Exception("IK fallita")
        return ik.q

    async def send_joint_goal(self, arm_q, torso_q=0.2, duration_sec=3):
        # --- Torso ---
        torso_goal = FollowJointTrajectory.Goal()
        torso_goal.trajectory.joint_names = ['torso_lift_joint']
        pt_torso = JointTrajectoryPoint()
        pt_torso.positions = [torso_q]
        pt_torso.time_from_start = Duration(sec=duration_sec)
        torso_goal.trajectory.points = [pt_torso]

        # --- Arm ---
        arm_goal = FollowJointTrajectory.Goal()
        arm_goal.trajectory.joint_names = self.robot.qnames
        pt_arm = JointTrajectoryPoint()
        pt_arm.positions = arm_q.tolist()
        pt_arm.time_from_start = Duration(sec=duration_sec)
        arm_goal.trajectory.points = [pt_arm]

        future_arm = self.arm_client.send_goal_async(arm_goal)
        future_torso = self.torso_client.send_goal_async(torso_goal)

        await asyncio.gather(future_arm, future_torso)
        self.get_logger().info("Movimento eseguito.")

    def execute_callback(self, request, response):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        try:
            pick_pose = self.poses.get(request.object_id)
            place_pose = self.poses.get(request.target_id)

            if not pick_pose or not place_pose:
                raise Exception("Pose mancanti per uno o entrambi gli ID")

            self.get_logger().info(f"Pick: {request.object_id}, Place: {request.target_id}")

            T_pick = self.extract_pose(pick_pose)
            q_pick = self.compute_ik(T_pick)

            T_place = self.extract_pose(place_pose)
            q_place = self.compute_ik(T_place)

            loop.run_until_complete(self.send_joint_goal(q_pick))
            self.get_logger().info("Raggiunta posizione di pick")

            # Simula gripper chiuso

            loop.run_until_complete(self.send_joint_goal(q_place))
            self.get_logger().info("Raggiunta posizione di place")

            # Simula gripper aperto

            response.success = True
            response.message = "Pick and place completato"
        except Exception as e:
            response.success = False
            response.message = f"Errore: {str(e)}"

        return response


def main(args=None):
    rclpy.init(args=args)
    node = PickPlaceNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
