import math

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class LidarObstacleDetector(Node):

    def __init__(self):
        super().__init__('lidar_obstacle_detector')

        self.safe_distance = 1.0  # metres

        self.subscription = self.create_subscription(
            LaserScan,
            '/lidar',
            self.scan_callback,
            10
        )

        self.get_logger().info(
            'Live LiDAR obstacle detector started.'
        )

    def get_sector_distance(self, scan, min_angle, max_angle):

        distances = []

        for index, distance in enumerate(scan.ranges):

            angle = scan.angle_min + index * scan.angle_increment

            if min_angle <= angle <= max_angle:
                if math.isfinite(distance):
                    if scan.range_min <= distance <= scan.range_max:
                        distances.append(distance)

        return min(distances) if distances else float('inf')

    def scan_callback(self, scan):

        front = self.get_sector_distance(scan, -0.35, 0.35)
        left = self.get_sector_distance(scan, 0.785, 1.57)
        right = self.get_sector_distance(scan, -1.57, -0.785)

        self.get_logger().info(
            f'Front: {front:.2f} m | '
            f'Left: {left:.2f} m | '
            f'Right: {right:.2f} m'
        )

        if front >= self.safe_distance:
            self.get_logger().info('Path clear. Move forward.')

        elif left >= self.safe_distance or right >= self.safe_distance:

            if left > right:
                self.get_logger().info(
                    'Front blocked. Left has more measured clearance.'
                )
            else:
                self.get_logger().info(
                    'Front blocked. Right has more measured clearance.'
                )

        else:
            self.get_logger().warning(
                'No clear alternative detected. Stop and reassess.'
            )


def main(args=None):

    rclpy.init(args=args)

    detector = LidarObstacleDetector()

    try:
        rclpy.spin(detector)

    except KeyboardInterrupt:
        pass

    finally:
        detector.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
