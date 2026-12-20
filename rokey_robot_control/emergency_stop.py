#!/usr/bin/env python3
"""긴급 정지 노드.

구독: /emergency_stop (std_msgs/Bool) - True 수신 시 정지 래치 활성화
발행: /cmd_vel        (geometry_msgs/Twist) - 0 속도 publish
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Bool


class EmergencyStop(Node):
    def __init__(self) -> None:
        super().__init__('emergency_stop')
        self.declare_parameter('stop_timeout_sec', 0.5)
        self.timeout = float(self.get_parameter('stop_timeout_sec').value)

        self.is_stopped = False
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.sub = self.create_subscription(Bool, '/emergency_stop', self.on_stop, 10)
        self.timer = self.create_timer(self.timeout, self.publish_stop_if_needed)

        self.get_logger().info('EmergencyStop node started (waiting for /emergency_stop)')

    def on_stop(self, msg: Bool) -> None:
        self.is_stopped = bool(msg.data)
        if self.is_stopped:
            self.get_logger().warn('EMERGENCY STOP ACTIVATED! Publishing zero velocity.')
            self.publish_zero()
        else:
            self.get_logger().info('Emergency stop released.')

    def publish_zero(self) -> None:
        self.pub.publish(Twist())  # 모든 필드 0

    def publish_stop_if_needed(self) -> None:
        if self.is_stopped:
            self.publish_zero()


def main(args=None) -> None:
    rclpy.init(args=args)
    node = EmergencyStop()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
