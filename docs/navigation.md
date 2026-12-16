# Nav2 Launch & Verification Commands

Run each step in a sourced ROS 2 Humble environment (`source /opt/ros/humble/setup.bash` and `source ~/NIDAR-SLAM/workspace/install/setup.bash`).

---

## 1.

```bash
cd ~/NIDAR-SLAM/workspace
colcon build --symlink-install
source /opt/ros/humble/setup.bash
source ~/NIDAR-SLAM/workspace/install/setup.bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
echo "source ~/NIDAR-SLAM/workspace/install/setup.bash" >> ~/.bashrc
```
## 2.
```gz sim -s -v4 -r world.sdf```

## 3. 
```gz sim -g```

## 4. 
```sim_vehicle.py -v ArduCopter -f gazebo-iris --frame JSON --out=udp:127.0.0.1:14550```

## 5. 
```bash
source /opt/ros/humble/setup.bash
source ~/NIDAR-SLAM/workspace/install/setup.bash
ros2 launch slam nav2.launch.py
```

## 6. Publish Goal Pose (dummy point)
Make sure `iris_with_gimbal` is armed in `GUIDED` mode at 2.0 m altitude.
```bash
source /opt/ros/humble/setup.bash
source ~/NIDAR-SLAM/workspace/install/setup.bash
ros2 topic pub --once /goal_pose geometry_msgs/msg/PoseStamped "{
  header: {frame_id: 'odom'},
  pose: {
    position: {x: 1.152, y: 0.011, z: 0.0},
    orientation: {x: -0.001, y: 0.002, z: 0.0, w: 1.0}
  }
}"
```

## 6. Verify
```source /opt/ros/humble/setup.bash``` <br>
```source ~/NIDAR-SLAM/workspace/install/setup.bash``` <br>

### Check Nav2 lifecycle states(configure/activate if not active [3])
```ros2 lifecycle get /bt_navigator``` <br>
```ros2 lifecycle get /planner_server``` <br>
```ros2 lifecycle get /controller_server``` <br>