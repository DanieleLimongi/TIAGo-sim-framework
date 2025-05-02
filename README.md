# Tiago-Sim-Framework

This repository implements a simulation framework for the TIAGo robot to perform pick-and-place tasks using ROS 2, Gazebo, and AI-based modules for perception, control, and motion planning. Developed for the *Fondamenti di Robotica* course at Campus Bio-Medico University of Rome.

## Setup Instructions

To run the simulation locally, you need to download and install the TIAGo simulation environment.

> ⚠️ **Important:** The `tiago_public_ws` workspace must be installed **outside** of this repository (not inside `tiago-sim-framework`). This repository provides custom files to be copied into the `tiago_public_ws` workspace.

> 📎 **Reference:** The official TIAGo simulation repository is available here: [pal-robotics/tiago\_simulation](https://github.com/pal-robotics/tiago_simulation)

### Prerequisites

1. Install ROS 2 Humble by following the [official installation guide](https://docs.ros.org/en/humble/Installation.html).
2. Update packages and install dependencies:

```bash
sudo apt-get update
sudo apt-get install git python3-vcstool python3-rosdep python3-colcon-common-extensions
```

---

### Setting up the TIAGo Workspace

Create and configure the workspace **outside this repository**:

```bash
mkdir -p ~/tiago_public_ws/src
cd ~/tiago_public_ws
vcs import --input https://raw.githubusercontent.com/pal-robotics/tiago_tutorials/humble-devel/tiago_public.repos src
```

Install dependencies:

```bash
sudo rosdep init
rosdep update
rosdep install --from-paths src -y --ignore-src
```

Build and source the environment:

```bash
source /opt/ros/humble/setup.bash
colcon build --symlink-install
```

Source the workspace:

```bash
source ~/tiago_public_ws/install/setup.bash
```

You can also add the last line to your `~/.bashrc`.

---

### File Replacements (included in this repo)

Before launching the simulation, copy the following **custom files** from the `custom_tiago_files/` folder in this repository into your `tiago_public_ws`. These files should **replace or add to** the existing content, but **do not delete or overwrite unrelated files**.

1. Replace the launch file:

   * **Target path:** `~/tiago_public_ws/src/tiago_simulation/tiago_gazebo/launch/tiago_gazebo.launch.py`

2. Replace or add the world files:

   * **Target path:** `~/tiago_public_ws/src/pal_gazebo_worlds/world/`
   * Copy the files from `custom_tiago_files/world/` into this folder. Replace existing files only if they match in name.

3. Replace or add the model files:

   * **Target path:** `~/tiago_public_ws/src/pal_gazebo_worlds/models/`
   * Copy the contents from `custom_tiago_files/models/` into this folder. Preserve existing models; only overwrite if a model with the same name already exists.

These files include the environment for pick-and-place, ArUco markers, and custom objects.

After copying the files, rebuild the workspace:

```bash
colcon build
source ~/tiago_public_ws/install/setup.bash
```

---

### Launching the Simulation

To launch the TIAGo robot in Gazebo, run:

```bash
ros2 launch tiago_gazebo tiago_gazebo.launch.py is_public_sim:=True
```

### Running Task 1: Head Scan and ArUco Detection

To launch the full Task 1 setup, which includes head scanning and ArUco marker detection, run:

```bash
ros2 launch tiago_head_scan head_scan.launch.py
```

This will start both the head movement node and the ArUco detection node.

