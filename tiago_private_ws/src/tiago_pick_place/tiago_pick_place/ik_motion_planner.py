import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from spatialmath import SE3
from roboticstoolbox import ERobot
from builtin_interfaces.msg import Duration

class IKDirectCommander(Node):
    def __init__(self):
        super().__init__('ik_direct_commander')

        # Caricamento robot da URDF
        self.robot = ERobot.URDF('/home/rocco/Desktop/fondamenti_di_robotica/test/tiago_robot.urdf')
        self.arm_client = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')

        # Posizione finale desiderata
        # x=0.70, y=-0.03, z=0.74
        x, y, z = 0.70, -0.03, 0.74
        
        T_goal = SE3(x, y, z)*SE3.RPY(0, 0, 0)

        self.get_logger().info(f"Tentativo di raggiungere: x={x}, y={y}, z={z}")

        # Inversione cinematica
        sol = self.robot.ikine_LM(T_goal, q0 = self.robot.q)

        if not sol.success:
            error_msg = f"Inversione cinematica fallita. Motivo: {sol.reason if hasattr(sol, 'reason') else 'Motivo sconosciuto'}"
            self.get_logger().error(error_msg)
            return


        q_target = sol.q.tolist()
        joint_names = self.robot.qnames

        # Crea messaggio di traiettoria
        traj_msg = JointTrajectory()
        traj_msg.joint_names = joint_names

        point = JointTrajectoryPoint()
        point.positions = q_target
        point.time_from_start = Duration(sec=4)
        traj_msg.points = [point]

        # Invia l'action
        goal_msg = FollowJointTrajectory.Goal()
        goal_msg.trajectory = traj_msg

        self.arm_client.wait_for_server()
        self.arm_client.send_goal_async(goal_msg)
        self.get_logger().info("Comando inviato al braccio.")

def main(args=None):
    rclpy.init(args=args)
    node = IKDirectCommander()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
