from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    pkg_share = get_package_share_directory('rokey_robot_control')
    params = os.path.join(pkg_share, 'config', 'params.yaml')

    return LaunchDescription([
        Node(
            package='rokey_robot_control',
            executable='velocity_limiter',
            name='velocity_limiter',
            output='screen',
            parameters=[params],
        ),
        # emergency_stop 노드는 Mission 4에서 추가한 뒤 여기에 등록합니다.
    ])
