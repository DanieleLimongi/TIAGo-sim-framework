from setuptools import setup

package_name = 'tiago_head_scan'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/head_scan.launch.py']),  # 👈 questa riga è fondamentale
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='rocco',
    maintainer_email='rf.salazar@alcampus.it',
    description='Package per Task 1: movimento testa e rilevamento ArUco',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'head_movement_node = tiago_head_scan.head_movement_node:main',
            'aruco_detector_node = tiago_head_scan.aruco_detector_node:main',
        ],
    },
)
