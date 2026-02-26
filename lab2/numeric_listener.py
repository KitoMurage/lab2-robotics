import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_msgs.msg import Int8

class Listener(Node):
    def __init__(self):
        super().__init__('listener')
        self.string_subscription = self.create_subscription(String, 'chatter', self.string_callback, 10)
        self.int_subscription = self.create_subscription(Int8, 'numeric_chatter', self.int_callback, 10)
        self.subscription  # prevent unused variable warning

    def string_callback(self, msg):
        self.get_logger().info(f'I heard string: "{msg.data}"')

    def int_callback(self, msg):
        self.get_logger().info(f'I heard int: {msg.data}')
        
def main(args=None):
    rclpy.init(args=args)
    listener = Listener()
    rclpy.spin(listener)


if __name__ == '__main__':
    main()
