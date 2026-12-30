```python
import rclpy
from rclpy.node import Node
from ros_gz_interfaces.srv import SetEntityPose
import time


class DroneMovement(Node):

    def __init__(self):
        super().__init__('drone_movement')

        self.client = self.create_client(
            SetEntityPose,
            '/world/indoor_world/set_pose'
        )

        self.get_logger().info('Waiting for Gazebo service...')

        while not self.client.wait_for_service(timeout_sec=2.0):
            self.get_logger().info('Waiting for service...')

        self.get_logger().info(
            'Drone movement controller started!'
        )

    def move_drone(self, x, y, z):

        request = SetEntityPose.Request()

        request.entity.name = 'indoor_drone'
        request.entity.type = 2

        request.pose.position.x = float(x)
        request.pose.position.y = float(y)
        request.pose.position.z = float(z)

        request.pose.orientation.w = 1.0

        future = self.client.call_async(request)

        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:

            if future.result().success:
                self.get_logger().info(
                    f'Drone moved to X={x}, Y={y}, Z={z}'
                )
            else:
                self.get_logger().error(
                    'Gazebo rejected the drone movement request!'
                )

        else:
            self.get_logger().error(
                'Drone movement failed!'
            )


def main():

    rclpy.init()

    drone = DroneMovement()

    waypoints = [
        (-2.0, 1.0, 1.2),
        (0.0, 1.0, 1.2),
        (0.0, -1.0, 1.2),
        (-2.0, -1.0, 1.2),
        (-3.0, 0.0, 1.2)
    ]

    for point in waypoints:

        drone.move_drone(*point)

        time.sleep(2)

    drone.get_logger().info(
        'Drone completed its path!'
    )

    drone.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```
