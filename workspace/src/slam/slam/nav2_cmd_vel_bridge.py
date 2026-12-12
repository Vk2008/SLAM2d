#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class Nav2CmdVelBridge(Node):
    def __init__(self):
        super().__init__('nav2_cmd_vel_bridge')

        self.declare_parameter('max_linear_vel', 0.5)
        self.declare_parameter('max_yaw_vel', 0.5)
        # Set to -1.0 if your drone's body frame requires inverting lateral or yaw signs
        self.declare_parameter('linear_y_sign', 1.0)
        self.declare_parameter('angular_z_sign', 1.0)

        self.max_linear_vel = float(self.get_parameter('max_linear_vel').value)
        self.max_yaw_vel = float(self.get_parameter('max_yaw_vel').value)
        self.linear_y_sign = float(self.get_parameter('linear_y_sign').value)
        self.angular_z_sign = float(self.get_parameter('angular_z_sign').value)

        self.cmd_pub = self.create_publisher(
            Twist,
            '/mavros/setpoint_velocity/cmd_vel_unstamped',
            10,
        )
        self.cmd_sub = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_vel_callback,
            10,
        )

    def _clamp(self, val: float, limit: float) -> float:
        return max(-limit, min(limit, val))

    def cmd_vel_callback(self, msg: Twist) -> None:
        out = Twist()
        out.linear.x = self._clamp(msg.linear.x, self.max_linear_vel)
        out.linear.y = self._clamp(
            msg.linear.y * self.linear_y_sign, self.max_linear_vel
        )
        out.linear.z = 0.0
        out.angular.z = self._clamp(
            msg.angular.z * self.angular_z_sign, self.max_yaw_vel
        )
        self.cmd_pub.publish(out)


def main(args=None):
    rclpy.init(args=args)
    node = Nav2CmdVelBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        zero_twist = Twist()
        node.cmd_pub.publish(zero_twist)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()