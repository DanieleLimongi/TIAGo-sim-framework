import threading
import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger
from geometry_msgs.msg import PoseStamped
from tiago_custom_interfaces.srv import ExecutePickPlaceTask
import asyncio


class StateMachine(Node):
    def __init__(self):
        super().__init__('state_machine_async')

        # Pose marker inizializzate a None
        self.poses = {
            'pringles': None,
            'cocacola': None,
            'place_pringles': None,
            'place_cocacola': None
        }

        # Task sequenza
        self.tasks = [
            ('cocacola', 'place_cocacola'),
            ('pringles', 'place_pringles')
        ]

        # Sottoscrizioni
        self.create_subscription(PoseStamped, '/aruco_marker/numero_1', lambda msg: self.poses.update({'pringles': msg}), 10)
        self.create_subscription(PoseStamped, '/aruco_marker/numero_2', lambda msg: self.poses.update({'cocacola': msg}), 10)
        self.create_subscription(PoseStamped, '/aruco_marker/numero_3', lambda msg: self.poses.update({'place_pringles': msg}), 10)
        self.create_subscription(PoseStamped, '/aruco_marker/numero_4', lambda msg: self.poses.update({'place_cocacola': msg}), 10)

        # Client
        self.pick_place_client = self.create_client(ExecutePickPlaceTask, '/tiago_pick_place/execute_task')
        self.init_client = self.create_client(Trigger, '/initial_config/trigger')


    async def wait_for_all_poses(self):
        self.get_logger().info("In attesa dei marker ArUco...")
        while not all(self.poses.values()):
            await asyncio.sleep(0.5)
        self.get_logger().info("Tutte le pose ricevute!")


    async def wait_for_future(self, future):
        while not future.done():
            await asyncio.sleep(0.1)
        return future.result()


    async def call_initial_config(self):
        self.get_logger().info("Richiesta di configurazione iniziale...")
        if not self.init_client.wait_for_service(timeout_sec=5.0):
            self.get_logger().error("Servizio di inizializzazione non disponibile.")
            return False

        req = Trigger.Request()
        future = self.init_client.call_async(req)
        res = await self.wait_for_future(future)

        if res.success:
            self.get_logger().info("Inizializzazione completata.")
            return True
        else:
            self.get_logger().error(f"Inizializzazione fallita: {res.message}")
            return False    
        

    async def execute_pick_place(self, obj, tgt):
        self.get_logger().info(f"Eseguo: pick '{obj}' → place '{tgt}'")

        if not self.pick_place_client.wait_for_service(timeout_sec=5.0):
            self.get_logger().error("Servizio pick-place non disponibile.")
            return

        self.get_logger().info("Servizio pick-place disponibile, procedo...")

        req = ExecutePickPlaceTask.Request()
        req.object_name = obj
        req.pick_pose = self.poses[obj]
        req.place_pose = self.poses[tgt]


        future = self.pick_place_client.call_async(req)
        res = await self.wait_for_future(future)

        if res.success:
            self.get_logger().info(f"Task completato: {res.message}")
        else:
            self.get_logger().error(f"Errore task: {res.message}")

    async def wait_for_initial_motion_completion(self):
        client = self.create_client(Trigger, '/initial_config/completed')
        self.get_logger().info("Aspetto che il movimento iniziale sia finito...")
        while not client.wait_for_service(timeout_sec=1.0):
            await asyncio.sleep(0.5)

        req = Trigger.Request()
        while True:
            future = client.call_async(req)
            res = await self.wait_for_future(future)
            if res.success:
                self.get_logger().info("Movimento iniziale completato!")
                break
            await asyncio.sleep(0.5)

    async def wait_for_pick_place_completion(self):
        client = self.create_client(Trigger, '/pick_place/completed')
        self.get_logger().info("Aspetto che il task pick-place sia finito...")
        while not client.wait_for_service(timeout_sec=1.0):
            await asyncio.sleep(0.5)

        req = Trigger.Request()
        while True:
            future = client.call_async(req)
            res = await self.wait_for_future(future)
            if res.success:
                self.get_logger().info("Task pick-place completato!")
                break
            await asyncio.sleep(0.5)




    async def main(self):
        """"Funzione principale per eseguire la sequenza asincrona."""
        await self.wait_for_all_poses()                                 # 1. Attendi tutte le pose
        success = await self.call_initial_config()                      # 2. Esegui la configurazione iniziale 
        if not success:                                                
            return
        await self.wait_for_initial_motion_completion()
        for obj, tgt in self.tasks:
            await self.execute_pick_place(obj, tgt)
            await self.wait_for_pick_place_completion()

            # self.get_logger().info(f"Simulazione pick '{obj}' e place '{tgt}'")

        self.get_logger().info("Tutti i task sono stati eseguiti.")


def main(args=None):
    rclpy.init(args=args)
    node = StateMachine()

    # Thread per ROS
    executor_thread = threading.Thread(target=rclpy.spin, args=(node,))
    executor_thread.start()

    # Esegui la pipeline asincrona
    loop = asyncio.get_event_loop()
    loop.run_until_complete(node.main())

    node.destroy_node()
    rclpy.shutdown()
    executor_thread.join()


if __name__ == '__main__':
    main()
