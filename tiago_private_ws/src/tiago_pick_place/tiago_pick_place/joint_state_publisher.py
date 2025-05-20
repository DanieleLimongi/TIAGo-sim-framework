import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64MultiArray

class JointStateReader(Node):
    def __init__(self):
        super().__init__('joint_state_reader')

        # Ordine dei giunti desiderati
        self.ordered_joints = [
            'torso_lift_joint',
            'arm_1_joint', 'arm_2_joint', 'arm_3_joint',
            'arm_4_joint', 'arm_5_joint', 'arm_6_joint', 'arm_7_joint'
        ]

        self.subscription = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_state_callback,
            10
        )

        # Publisher per q_vector
        self.publisher_ = self.create_publisher(Float64MultiArray, '/joint_config_vector', 10)

        self.current_joint_positions = {}

    def joint_state_callback(self, msg):
        # Aggiorna solo i giunti di interesse
        for name, position in zip(msg.name, msg.position):
            if name in self.ordered_joints:
                self.current_joint_positions[name] = position

        # Costruisce e pubblica il vettore se tutti i giunti sono disponibili
        if all(j in self.current_joint_positions for j in self.ordered_joints):
            q_vector = [round(self.current_joint_positions[j], 2) for j in self.ordered_joints]

            msg_out = Float64MultiArray()
            msg_out.data = q_vector
            self.publisher_.publish(msg_out)

            self.get_logger().info(f'Pubblicato q_vector: {q_vector}')

def main(args=None):
    rclpy.init(args=args)
    node = JointStateReader()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
