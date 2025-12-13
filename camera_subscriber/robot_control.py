#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point, Twist

class RobotControl(Node):
    def __init__(self):
        super().__init__('robot_control')
        
        self.subscription = self.create_subscription(
            Point, 
            '/point', 
            self.listener_callback, 
            10
        )
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.threshold_y = 200.0

    def listener_callback(self, msg):
        twist = Twist()
        
        if msg.y < self.threshold_y:
           
            twist.linear.x = 0.2
            self.get_logger().info('DO PRZODU')
        else:
            
            twist.linear.x = -0.2
            self.get_logger().info('DO TYŁU')

        self.publisher_.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = RobotControl()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()