# File: tiago_pick_place_node.py

import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
import roboticstoolbox as rtb
from roboticstoolbox import ERobot
from spatialmath import SE3

class StateMachine(Node):
    def __init__(self):
        super().__init__('StateMachine')

        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')
        self.robot = ERobot.URDF('/home/rocco/Desktop/fondamenti_di_robotica/test/tiago_robot.urdf')

    
        self.move_to_point()

    def move_to_point(self):
        # Costruzione SE3 con sola traslazione
        # target_pose = SE3(1.5, 0.62, 0.75) * SE3.RPY(0, 1.57, 0)  
        target_pose = SE3(0, 0, 0) * SE3.RPY(0, 0, 0)
 

        # Inversione cinematica
        ik = self.robot.ikine_LM(target_pose)
        if not ik.success:
            self.get_logger().error(f'IK fallita.')
            self.get_logger().error(f'Reason: {ik.reason}')
            self.get_logger().error(f'Residual: {ik.residual}')
            self.get_logger().error(f'Iterations: {ik.iterations}, Searches: {ik.searches}')
            return

        # Pianificazione traiettoria
        import numpy as np
        traj = self.robot.jtraj(np.array(self.robot.q), np.array(ik.q), 50)
        self.send_trajectory(traj.q)
        self.get_logger().info(f'Movimento verso x={x}, y={y}, z={z} inviato.')

    def send_trajectory(self, q_traj):
        goal_msg = FollowJointTrajectory.Goal()
        goal_msg.trajectory = JointTrajectory()
        goal_msg.trajectory.joint_names = [
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint',
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]

        points = []
        for i, q in enumerate(q_traj):
            point = JointTrajectoryPoint()
            point.positions = q.tolist()
            point.time_from_start.sec = int(i * 0.1)
            points.append(point)

        goal_msg.trajectory.points = points

        self.arm_client.wait_for_server()
        self.arm_client.send_goal_async(goal_msg)

def main(args=None):
    rclpy.init(args=args)
    node = StateMachine()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
