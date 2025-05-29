import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
import numpy as np
from spatialmath import SE3
from spatialmath.base import trnorm
from scipy.spatial.transform import Rotation as Rot
from roboticstoolbox import ERobot

class MoveToInitialPose(Node):
    def __init__(self):
        super().__init__('move_to_initial_pose')
        self.robot = ERobot.URDF('/home/rocco/Desktop/fondamenti_di_robotica/test/tiago_robot.urdf')

        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')
        self.torso_client = ActionClient(self, FollowJointTrajectory, '/torso_controller/follow_joint_trajectory')

        self.arm_client.wait_for_server()
        self.torso_client.wait_for_server()

        self.get_logger().info("Server disponibili. Calcolo traiettoria verso T1 passando per step intermedi.")
        self.execute_motion()

    def build_T_goal(self, pos, side='left'):
        R_BASE = np.array([
            [-1.99960008e-02,  1.99960008e-02, -9.99600080e-01],
            [ 9.99800040e-01,  1.99960008e-04, -1.99960008e-02],
            [-1.99960008e-04, -9.99800040e-01, -1.99960008e-02]
        ])
        R_Y_180 = Rot.from_euler('y', 180, degrees=True).as_matrix()
        R_goal = R_BASE @ R_Y_180 if side.lower() == 'right' else R_BASE
        T = np.eye(4)
        T[:3, :3] = R_goal
        T[:3, 3] = pos
        return SE3(trnorm(T))

    def execute_motion(self):
        # Step intermedi da sequential_initial_config_node
        q_start = np.array([0.15, 0.5, -1.34, -0.48, 1.94, -1.49, 1.37, 0.0])
        q_intermedia = np.array([0.15, 0.00038, -0.00016, -0.000009, -0.000061, 0.000044, 0.00196, 0.00042])
        q_finale = np.array([0.35, 0.07, 0.1, -3.1, 1.36, 2.05, 0.01, -0.05])

        T_mid = self.build_T_goal(np.array([0.6, -0.10, 0.72]), side='left')
        sol = self.robot.ikine_LM(T_mid, q0=q_finale, joint_limits=True)
        if not sol.success:
            self.get_logger().error("IK fallita per T intermedia")
            return
        q_intermedia_2 = sol.q
        # Target T1
        T1 = self.build_T_goal(np.array([0.6, 0.10, 0.72]), side='left')
        sol = self.robot.ikine_LM(T1, q0 = q_intermedia, joint_limits=True)
        if not sol.success:
            self.get_logger().error("IK fallita per T1")
            return
        q_T1 = sol.q

        # Traiettoria concatenata
        N = 50
        q_traj = np.vstack((
            np.linspace(q_start, q_intermedia, N),
            np.linspace(q_intermedia, q_finale, N),
            np.linspace(q_finale, q_intermedia_2, N),
            np.linspace(q_intermedia_2, q_T1, N)
        ))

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

        self.arm_client.send_goal_async(arm_goal)
        self.torso_client.send_goal_async(torso_goal)
        self.get_logger().info("Traiettoria completa fino a T1 inviata.")

def main(args=None):
    rclpy.init(args=args)
    node = MoveToInitialPose()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
