#!/usr/bin/env python3
"""cmd_vel 속도 제한 노드.

입력:  /cmd_vel_in  (geometry_msgs/Twist)
출력:  /cmd_vel      (geometry_msgs/Twist) - 제한된 속도
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


def clamp(value: float, limit: float) -> float:
    """value를 [-limit, limit] 범위로 제한한다."""
    limit = abs(limit)
    return max(-limit, min(limit, value))


class VelocityLimiter(Node):
    def __init__(self) -> None:
        super().__init__('velocity_limiter')

        # 파라미터 선언 (config/params.yaml에서 덮어쓸 수 있음)
        self.declare_parameter('max_linear', 0.22)   # m/s
        self.declare_parameter('max_angular', 2.84)  # rad/s

        self.max_linear = float(self.get_parameter('max_linear').value)
        self.max_angular = float(self.get_parameter('max_angular').value)

        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.sub = self.create_subscription(Twist, '/cmd_vel_in', self.on_cmd, 10)

        self.get_logger().info(
            f'VelocityLimiter started (max_linear={self.max_linear}, max_angular={self.max_angular})'
        )

    def on_cmd(self, msg: Twist) -> None:
        out = Twist()
        out.linear.x = clamp(msg.linear.x, self.max_linear)
        out.linear.y = clamp(msg.linear.y, self.max_linear)
        out.linear.z = clamp(msg.linear.z, self.max_linear)
        out.angular.x = clamp(msg.angular.x, self.max_angular)
        out.angular.y = clamp(msg.angular.y, self.max_angular)
        out.angular.z = clamp(msg.angular.z, self.max_angular)
        self.pub.publish(out)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = VelocityLimiter()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
