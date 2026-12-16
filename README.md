# RoverMPC

Nav2 MPPI path following for a differential-drive rover with a ZED 2i camera, without a global map.

A script generates a cubic Bezier path, and MPPI follows it from the start pose to 5 m ahead and 5 m to the right.

## Requirements

- Ubuntu with ROS 2 and Nav2
- For the real rover: ZED 2i, [zed-ros2-wrapper](https://github.com/stereolabs/zed-ros2-wrapper) and an NVIDIA GPU
- No camera or GPU is needed for the fake rover

## Install

```bash
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/Opolalala/RoverMPC.git
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

Run `source ~/ros2_ws/install/setup.bash` in every new terminal.

## Run

**1. Start a rover (pick one)**

```bash
ros2 run mppi_controller fake_rover                                  # simulation
ros2 launch zed_wrapper zed_camera.launch.py camera_model:=zed2i  # real camera
```

**2. Start Nav2**

```bash
ros2 launch mppi_controller bringup.launch.py
```

**3. Send the path**

```bash
ros2 run mppi_controller path_publisher
```

Press `Ctrl+C` to cancel.

## Files

| Path | Purpose |
|---|---|
| `config/nav2_params.yaml` | MPPI, costmap, smoother and collision monitor settings |
| `launch/bringup.launch.py` | Starts the Nav2 nodes |
| `mppi_controller/path_publisher.py` | Builds and sends the path |
| `mppi_controller/fake_rover.py` | Simulated odometry, TF and empty point cloud |

## Notes

- `/cmd_vel` is a `geometry_msgs/Twist` in m/s and rad/s. A motor driver that expects other units needs a converter.
- For obstacle avoidance, `stvl_layer` must be listed under the costmap `plugins` in `config/nav2_params.yaml`.
