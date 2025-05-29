from setuptools import find_packages, setup

package_name = 'tiago_pick_place'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/pick_place.launch.py']), 
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='rocco',
    maintainer_email='rf.salazar@alcampus.it',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'state_machine_node = tiago_pick_place.state_machine_node:main',
            'joint_state_publisher = tiago_pick_place.joint_state_publisher:main',
            'test_grip = tiago_pick_place.test_grip:main',
            'pick_place_executor = tiago_pick_place.pick_place_executor:main',
            'sequential_initial_config_node = tiago_pick_place.sequential_initial_config_node:main',
            'execute_motion_node = tiago_pick_place.execute_motion_node:main',
            'move_to_initial_pose_node = tiago_pick_place.move_to_initial_pose_node:main',
            'take_test = tiago_pick_place.take_test:main',
        ],
    },
)
