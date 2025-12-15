#!/bin/bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash

# Log the attempt
echo "Simulation Triggered at $(date)" >> simulation_log.txt

# Send the Trajectory Command (Repeats 20 times to ensure the robot hears it, then stops)
ros2 topic pub -r 10 -t 20 /scaled_joint_trajectory_controller/joint_trajectory trajectory_msgs/msg/JointTrajectory "{
  joint_names: [
    'shoulder_pan_joint', 
    'shoulder_lift_joint', 
    'elbow_joint', 
    'wrist_1_joint', 
    'wrist_2_joint', 
    'wrist_3_joint'
  ], 
  points: [{
    positions: [0.5, -1.0, 0.5, 0.0, 0.0, 0.0], 
    time_from_start: {sec: 2, nanosec: 0}
  }]
}"
