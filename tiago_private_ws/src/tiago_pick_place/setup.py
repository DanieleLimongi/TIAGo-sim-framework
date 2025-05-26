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
            'ik_motion_planner = tiago_pick_place.ik_motion_planner:main',
            'test_move = tiago_pick_place.test_move:main',
            'joint_state_publisher = tiago_pick_place.joint_state_publisher:main',
            'initial_config_node = tiago_pick_place.initial_config_node:main',
            'test_grip = tiago_pick_place.test_grip:main',
            'test_move_2 = tiago_pick_place.test_move_2:main',
            'test_move_3 = tiago_pick_place.test_move_3:main',
            'pick_place_executor = tiago_pick_place.pick_place_executor:main',
            'sequential_initial_config_node = tiago_pick_place.sequential_initial_config_node:main',
        ],
    },
)
