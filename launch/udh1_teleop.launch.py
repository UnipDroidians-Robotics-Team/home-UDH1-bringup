import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    udh1_description_dir = get_package_share_directory(
        'udh1_description'
    )

    udh1_bringup_dir = get_package_share_directory(
        'udh1_bringup'
    )

    urdf_file = os.path.join(
        udh1_description_dir,
        'urdf',
        'udh1.urdf'
    )
    
    filter_params = os.path.join(
    	get_package_share_directory('udh1_navigation'),
    	'params',
    	'laser_filters.yaml'
    )

    with open(urdf_file, 'r') as f:
        robot_description = f.read()

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[
            {
                'robot_description': robot_description,
                'use_sim_time': False
            }
        ]
    )

    base_driver = Node(
        package='udh1_navigation',
        executable='base_driver',
        name='base_driver',
        output='screen'
    )

    safe_stop = Node(
        package='udh1_navigation',
        executable='safe_stop',
        name='safe_stop',
        output='screen'
    )

    lidar = Node(
        package='sllidar_ros2',
        executable='sllidar_node',
        name='sllidar_node',
        output='screen',
        parameters=[
            {
                'channel_type': 'serial',
                'serial_port': '/dev/ttyUSB0',
                'serial_baudrate': 460800,
                'frame_id': 'laser_frame',
                'inverted': False,
                'angle_compensate': True,
        	'publish_scan': True,
                'use_sim_time': False
            }
        ],
        remappings=[
            ('scan', '/scan_raw'),
        ]
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=[
            '-d',
            os.path.join(
                udh1_bringup_dir,
                'rviz',
                'nav2_udh1.rviz'
            )
        ]
    )
    
    lidar_filtro = Node(
    	package='laser_filters',
    	executable='scan_to_scan_filter_chain',
    	name='laser_filter',
    	parameters=[filter_params],
    	remappings=[
    	    ('scan', 'scan_raw'),
    	    ('scan_filtered', 'scan_limpo'),
    	]
    )

    return LaunchDescription([
        robot_state_publisher,
        base_driver,
        safe_stop,
        lidar,
        lidar_filtro,
        rviz
    ])
