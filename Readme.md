# ROS 2 Code Validator & Simulation Interface

## Project Overview
This project is a Full Stack Robotics Application designed to validate ROS 2 packages via a web interface and trigger real-time simulations in Gazebo. It bridges the gap between web technologies (Flask) and robotic control systems (ROS 2 Jazzy).

**Key Features:**
* **Automated Validation:** Parses uploaded `.zip` files to ensure valid ROS 2 package structure (checks for `package.xml` and correct build artifacts).
* **Web-to-ROS Bridge:** A user-friendly web dashboard that communicates with the underlying ROS 2 middleware.
* **Live Simulation Trigger:** Executes trajectory commands to a **UR5e Robotic Arm** in Gazebo Harmonic upon successful validation.

## Tech Stack
* **OS:** Ubuntu 24.04
* **Middleware:** ROS 2 Jazzy Jalisco
* **Simulation:** Gazebo Harmonic (gz-sim)
* **Backend:** Python (Flask)
* **Scripting:** Bash (for environment sourcing and ROS execution)

## Prerequisites
Ensure the following are installed:
* ROS 2 Jazzy (Desktop Full)
* `ur_simulation_gz` package (Universal Robots simulation)
* Python 3 and Flask (`pip install flask`)

## Installation & Setup

1. **Clone/Download the Repository**
   Navigate to the project directory:
   `cd ~/ros_code_checker`

2. **Make the Runner Script Executable**
   The `runner.sh` script handles the communication between the web server and the ROS topics.
   `chmod +x runner.sh`

## Usage Instructions

To run the full application, you need **two separate terminals**.

### Terminal 1: Launch the Simulation
Start the Gazebo environment with the UR5e robot.
```bash
source ~/ros2_ws/install/setup.bash
ros2 launch ur_simulation_gz ur_sim_control.launch.py ur_type:=ur5e
