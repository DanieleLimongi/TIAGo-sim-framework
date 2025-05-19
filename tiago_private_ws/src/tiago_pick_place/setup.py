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
            'bringup_config_node = tiago_pick_place.bringup_config_node:main',
            'state_machine_node = tiago_pick_place.state_machine_node:main',
            'ik_motion_planner = tiago_pick_place.ik_motion_planner:main',
        ],
    },
)
