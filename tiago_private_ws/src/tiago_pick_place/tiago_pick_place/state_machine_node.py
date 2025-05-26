import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
import roboticstoolbox as rtb
from roboticstoolbox import ERobot
from spatialmath import SE3
from geometry_msgs.msg import PoseStamped
from tiago_custom_interfaces.srv import ExecutePickPlaceTask
from rclpy.executors import Future

class StateMachine(Node):
    def __init__(self):
        super().__init__('StateMachine')

        self.poses = {
            'pringles': None,
            'cocacola': None,
            'place_pringles': None,
            'place_cocacola': None
        }
 
        self.create_subscription(PoseStamped, '/aruco_marker/numero_1', lambda msg: self.poses.update({'pringles': msg}), 10)
        self.create_subscription(PoseStamped, '/aruco_marker/numero_2', lambda msg: self.poses.update({'cocacola': msg}), 10)
        self.create_subscription(PoseStamped, '/aruco_marker/numero_3', lambda msg: self.poses.update({'place_pringles': msg}), 10)
        self.create_subscription(PoseStamped, '/aruco_marker/numero_4', lambda msg: self.poses.update({'place_cocacola': msg}), 10)

        # client per il pick&place
        self.pick_place_client = self.create_client(ExecutePickPlaceTask, '/tiago_pick_place/execute_task')

        # client per l'inizializzazione
        self.init_client = self.create_client(Trigger, '/initial_config/trigger')

        self.tasks = [
            ('cocacola', 'place_cocacola'),
            ('pringles', 'place_pringles')
        ]
        self.current_task_index = 0
        self.all_poses_ready = False
        self.init_done = False

        self.create_timer(1.0, self.check_and_start)

    def check_and_start(self):
        if not self.all_poses_ready and all(self.poses.values()):
            self.get_logger().info("Tutte le pose sono pronte. Eseguo inizializzazione robot.")
            self.all_poses_ready = True
            self.call_initial_config()

    def call_initial_config(self):
        if not self.init_client.wait_for_service(timeout_sec=2.0):
            self.get_logger().error("Service /initial_config/trigger non disponibile")
            return
        req = Trigger.Request()
        future = self.init_client.call_async(req)
        future.add_done_callback(self.init_response_callback)

    def init_response_callback(self, future):
        try:
            res = future.result()
        except Exception as e:
            self.get_logger().error(f"Errore chiamata init: {e}")
            return

        if not res.success:
            self.get_logger().error(f"Init fallita: {res.message}")
            return

        self.get_logger().info("Init completata, avvio pick-and-place.")
        # ora sì, lancia il primo task
        self.execute_next_task()

    def execute_next_task(self):
        if self.current_task_index >= len(self.tasks):
            self.get_logger().info("Tutti i task completati.")
            return

        obj, tgt = self.tasks[self.current_task_index]

        req = ExecutePickPlaceTask.Request()
        req.pick_pose = self.poses[obj]
        req.place_pose = self.poses[tgt]

        self.get_logger().info(f"Eseguo pick '{obj}' → place '{tgt}'")
        fut = self.pick_place_client.call_async(req)
        fut.add_done_callback(self.task_done_callback)


    def task_done_callback(self, future):
        try:
            response = future.result()
            if response.success:
                self.get_logger().info(f"Task {self.current_task_index+1} completato: {response.message}")
            else:
                self.get_logger().error(f"Task {self.current_task_index+1} fallito: {response.message}")
        except Exception as e:
            self.get_logger().error(f"Errore nell'esecuzione del servizio: {str(e)}")

        self.current_task_index += 1
        self.execute_next_task()

def main(args=None):
    rclpy.init(args=args)
    node = StateMachine()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()