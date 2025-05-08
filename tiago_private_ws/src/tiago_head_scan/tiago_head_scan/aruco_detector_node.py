import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from geometry_msgs.msg import PoseStamped
from cv_bridge import CvBridge
import cv2
import numpy as np
from scipy.spatial.transform import Rotation as R
import tf2_ros
import tf2_geometry_msgs


class ArucoDetector(Node):
    def __init__(self):
        super().__init__('aruco_detector')

        self.bridge = CvBridge()

        # ArUco parameters
        self.marker_size = 0.06  # 6 cm
        self.aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
        self.aruco_params = cv2.aruco.DetectorParameters_create()

        # Camera calibration
        self.camera_matrix = None
        self.dist_coeffs = None

        # Subscribers alla camera, camera info e tf
        self.create_subscription(Image, '/head_front_camera/rgb/image_raw', self.image_callback, 10)
        self.create_subscription(CameraInfo, '/head_front_camera/rgb/camera_info', self.camera_info_callback, 10)

        # Publishers
        """
        self.pub_pose_camera = self.create_publisher(PoseStamped, '/aruco_marker/pose_camera', 10)
        self.pub_pose_base = self.create_publisher(PoseStamped, '/aruco_marker/pose_base', 10)
        """
        self.pub_marker_1 = self.create_publisher(PoseStamped, '/aruco_marker/numero_1', 10)
        self.pub_marker_2 = self.create_publisher(PoseStamped, '/aruco_marker/numero_2', 10)
        self.pub_marker_3 = self.create_publisher(PoseStamped, '/aruco_marker/numero_3', 10)
        self.pub_marker_4 = self.create_publisher(PoseStamped, '/aruco_marker/numero_4', 10)

        

        # TF2 buffer e listener
        self.tf_buffer = tf2_ros.Buffer()
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer, self)

    def camera_info_callback(self, msg):
        self.camera_matrix = np.array(msg.k).reshape((3, 3))
        self.dist_coeffs = np.array(msg.d)
        if not hasattr(self, 'camera_logged'):
            self.get_logger().info("Camera calibration received.")
            self.camera_logged = True


    def image_callback(self, msg):
        if self.camera_matrix is None or self.dist_coeffs is None:
            self.get_logger().warn('Waiting for camera info...')
            return

        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)

        corners, ids, _ = cv2.aruco.detectMarkers(gray, self.aruco_dict, parameters=self.aruco_params)

        if ids is not None:
            rvecs, tvecs, _ = cv2.aruco.estimatePoseSingleMarkers(
                corners, self.marker_size, self.camera_matrix, self.dist_coeffs)

            for i, marker_id in enumerate(ids):
                rvec = rvecs[i][0]
                tvec = tvecs[i][0]

                # self.get_logger().info(f'Marker ID: {marker_id[0]} - Camera Frame Pos: {tvec.round(3)}')

                # -------- POSE IN CAMERA FRAME --------
                pose_cam = PoseStamped()
                pose_cam.header.stamp = self.get_clock().now().to_msg()
                pose_cam.header.frame_id = 'head_front_camera_optical_frame'

                pose_cam.pose.position.x = float(tvec[0])
                pose_cam.pose.position.y = float(tvec[1])
                pose_cam.pose.position.z = float(tvec[2])

                rotation_matrix, _ = cv2.Rodrigues(rvec)
                transform_matrix = np.eye(4)
                transform_matrix[:3, :3] = rotation_matrix
                quat = R.from_matrix(rotation_matrix).as_quat()  # [x, y, z, w]

                pose_cam.pose.orientation.x = quat[0]
                pose_cam.pose.orientation.y = quat[1]
                pose_cam.pose.orientation.z = quat[2]
                pose_cam.pose.orientation.w = quat[3]

                # self.get_logger().info(f"Pose in camera frame: {pose_cam}")

                # self.pub_pose_camera.publish(pose_cam)

                # -------- POSE IN BASE FRAME --------
                try:
                    transform = self.tf_buffer.lookup_transform(
                        'base_footprint',
                        # 'head_front_camera_color_optical_frame',
                        'head_front_camera_optical_frame',
                        rclpy.time.Time())
                    
                    #self.get_logger().info(f"Trasformazione trovata! :) - Transform: {transform}")

                    pose_base = tf2_geometry_msgs.do_transform_pose_stamped(pose_cam, transform) # ERRORE QUi

                    if marker_id[0] == 1:
                        self.pub_marker_1.publish(pose_base)
                        self.get_logger().info(f"Marker 1 detected")
                    elif marker_id[0] == 2:
                        self.pub_marker_2.publish(pose_base)
                    elif marker_id[0] == 3:
                        self.pub_marker_3.publish(pose_base)
                    elif marker_id[0] == 4:
                        self.pub_marker_4.publish(pose_base)

                    # self.pub_pose_base.publish(pose_base)
                    # self.get_logger().info(f"Trasformazione riuscita. pose_base è: {pose_base}")

                    self.get_logger().info(f'Marker ID: {marker_id[0]} - Base Frame Pos: '
                                       f'x={pose_base.pose.position.x:.2f}, '
                                       f'y={pose_base.pose.position.y:.2f}, '
                                       f'z={pose_base.pose.position.z:.2f}')

                except Exception as e:
                    self.get_logger().warn(f'TF transform failed: {str(e)}')

            # Optional: show image
            cv2.aruco.drawDetectedMarkers(cv_image, corners, ids)
            for i in range(len(ids)):
                cv2.aruco.drawAxis(cv_image, self.camera_matrix, self.dist_coeffs, rvecs[i], tvecs[i], 0.03)
            cv2.imshow("Aruco Detection", cv_image)
            cv2.waitKey(1)


def main(args=None):
    rclpy.init(args=args)
    node = ArucoDetector()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
