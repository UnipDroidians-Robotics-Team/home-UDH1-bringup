from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    slam = Node(
	    package='slam_toolbox',
	    executable='async_slam_toolbox_node',
	    parameters=[{
		'scan_topic': '/scan_limpo',
		'min_laser_range': 0.1,
		'max_laser_range': 40.0,
		'use_scan_matching': True,
		'scan_buffer_size': 10
	    }]
	)

    return LaunchDescription([
        slam
    ])
