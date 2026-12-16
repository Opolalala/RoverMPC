#!/usr/bin/env python3
"""Stands in for the rover and ZED: integrates /cmd_vel, publishes odom, TF and an empty cloud."""
import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, TransformStamped
from nav_msgs.msg import Odometry
from sensor_msgs.msg import PointCloud2, PointField
from tf2_ros import TransformBroadcaster


class FakeRover(Node):
    def __init__(self):
        super().__init__('fake_rover')
        self.x = self.y = self.yaw = self.v = self.w = 0.0
        self.last_cmd = self.last = self.get_clock().now()
        self.create_subscription(Twist, 'cmd_vel', self.on_cmd, 10)
        self.odom_pub = self.create_publisher(Odometry, '/zed/zed_node/odom', 10)
        self.cloud_pub = self.create_publisher(
            PointCloud2, '/zed/zed_node/point_cloud/cloud_registered', 10)
        self.tf = TransformBroadcaster(self)
        self.create_timer(0.02, self.step)

    def on_cmd(self, msg):
        self.v, self.w = msg.linear.x, msg.angular.z
        self.last_cmd = self.get_clock().now()

    def step(self):
        now = self.get_clock().now()
        dt = (now - self.last).nanoseconds * 1e-9
        self.last = now
        if (now - self.last_cmd).nanoseconds > 5e8:   # stop if commands stop
            self.v = self.w = 0.0
        self.yaw += self.w * dt
        self.x += self.v * math.cos(self.yaw) * dt
        self.y += self.v * math.sin(self.yaw) * dt
        stamp = now.to_msg()
        qz, qw = math.sin(self.yaw / 2), math.cos(self.yaw / 2)

        t = TransformStamped()
        t.header.stamp, t.header.frame_id = stamp, 'odom'
        t.child_frame_id = 'zed_camera_link'
        t.transform.translation.x, t.transform.translation.y = self.x, self.y
        t.transform.rotation.z, t.transform.rotation.w = qz, qw
        self.tf.sendTransform(t)

        o = Odometry()
        o.header, o.child_frame_id = t.header, t.child_frame_id
        o.pose.pose.position.x, o.pose.pose.position.y = self.x, self.y
        o.pose.pose.orientation.z, o.pose.pose.orientation.w = qz, qw
        o.twist.twist.linear.x, o.twist.twist.angular.z = self.v, self.w
        self.odom_pub.publish(o)

        c = PointCloud2()
        c.header.stamp, c.header.frame_id = stamp, 'zed_camera_link'
        c.height, c.width, c.point_step = 1, 0, 12
        c.fields = [PointField(name=n, offset=4 * i, datatype=PointField.FLOAT32, count=1)
                    for i, n in enumerate('xyz')]
        self.cloud_pub.publish(c)


def main():
    rclpy.init()
    rclpy.spin(FakeRover())


if __name__ == '__main__':
    main()
