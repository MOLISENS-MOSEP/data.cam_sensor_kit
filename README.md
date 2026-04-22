# Cam Sensor Kit

ROS 2 launch package for camera-based sensing and communication.

Includes:
- `v4l2_camera` node in namespace `/sensing/cam`
- optional `foxglove_bridge` launch for remote visualization/communication

## Usage

```bash
ros2 launch cam_sensor_kit_launch cam.launch.py
```

Disable Foxglove bridge:

```bash
ros2 launch cam_sensor_kit_launch cam.launch.py enable_foxglove:=false
```
