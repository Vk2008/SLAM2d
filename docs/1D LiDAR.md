Flight controller setup to use a 1D LiDAR (rangefinder) for altitude instead of the barometer

1. Simulation setup

* `world.sdf` has a downward-pointing 1D LiDAR attached to the drone. `drone.sdf` is not changed.
* `slam.launch.py` bridges the LiDAR reading into ROS, and the node `rangefinder_bridge.py` forwards it to the flight controller on `/mavros/rangefinder_sub`.
* In the VM, install the dependency and build (once):

```
sudo apt install -y ros-humble-diagnostic-updater
cd ~/SLAM-2D/workspace
colcon build --packages-select slam
source install/setup.bash
```

2. Ardupilot parameters

Type these in the Ardupilot terminal. Do it in two rounds, because most of the rangefinder parameters only appear after the first reboot.

Round 1:

```
param set RNGFND1_TYPE 10
reboot
```

Round 2 (wait until it is back). Run it in three parts:

First, refresh the parameter list on its own and wait for `Received ... parameters`. Without this, the next commands fail with `Unable to find parameter`.

```
param fetch
```

Then these can be pasted together. If one says `Unable to find parameter`, run it again.

```
param set RNGFND1_ORIENT 25
param set RNGFND1_MIN 0.02
param set RNGFND1_MAX 8.0
param set RNGFND1_GNDCLR 0.06
param set RNGFND1_ADDR 1
param set EK3_SRC1_POSZ 2
```

Check they were saved, then reboot on its own:

```
param show RNGFND1_*
param show EK3_SRC1_POSZ
reboot
```

* RNGFND1_TYPE=10 means the reading comes over MAVLINK (from MAVROS).
* RNGFND1_ORIENT=25 means the sensor points down.
* RNGFND1_GNDCLR is what the sensor reads when the drone is on the ground.
* EK3_SRC1_POSZ is the height source; 1 - Barometer; 2 - Rangefinder. This replaces `EK3_SRC1_POSZ 1` from the visual odometry setup.
* All of these are permanent between reboots of the firmware.

3. Running it

* Start Gazebo, then Ardupilot, then `ros2 launch slam slam.launch.py`. The ROS launch must be running, otherwise Ardupilot shows `PreArm: Rangefinder 1: No Data` and will not arm.
* Check that MAVROS is receiving the reading (it should say `Subscription count: 1`):

```
ros2 topic info /mavros/rangefinder_sub
```
