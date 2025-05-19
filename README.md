# Tiago-Sim-Framework

This repository implements a simulation framework for the TIAGo robot to perform pick-and-place tasks using ROS 2, Gazebo, and AI-based modules for perception, control, and motion planning. Developed for the *Fondamenti di Robotica* course at Campus Bio-Medico University of Rome.

## Setup Instructions

To run the simulation locally, the repository provides everything needed: it installs the official TIAGo simulation workspace and adds custom files for task execution.

> **Important:** The `tiago_public_ws` workspace is installed **automatically inside this repository** using shell scripts. You do not need to clone it manually.

> **Reference:** The official TIAGo simulation repository is available here: [pal-robotics/tiago\_simulation](https://github.com/pal-robotics/tiago_simulation)

---

### Quick Setup (Recommended)

To install prerequisites, download the TIAGo workspace, and copy custom simulation files, simply run:

```bash
./install_prerequisites.sh
./setting_workspace.sh
./overwrite_files.sh
```

> Make sure all scripts are executable:
>
> ```bash
> chmod +x install_prerequisites.sh setting_workspace.sh overwrite_files.sh
> ```

This will:

* Install required system packages (e.g., vcs, rosdep, colcon)
* Create and build the official `tiago_public_ws` workspace inside the repo
* Copy custom launch, model, and world files into the workspace

---

### Manual Setup (Advanced)

#### Prerequisites

Install ROS 2 Humble by following the [official installation guide](https://docs.ros.org/en/humble/Installation.html).

Update packages and install dependencies:

```bash
sudo apt-get update
sudo apt-get install git python3-vcstool python3-rosdep python3-colcon-common-extensions
```

If it's your first time using `rosdep`, run:

```bash
sudo rosdep init
rosdep update
```

---

### Setting up the TIAGo Workspace

Create and configure the workspace:

```bash
mkdir -p ./tiago_public_ws/src
cd ./tiago_public_ws
vcs import --input https://raw.githubusercontent.com/pal-robotics/tiago_tutorials/humble-devel/tiago_public.repos src
```

Install dependencies:

```bash
rosdep install --from-paths src -y --ignore-src
```

Build and source the environment:

```bash
source /opt/ros/humble/setup.bash
colcon build --symlink-install
```

Source the workspace:

```bash
source ./install/setup.bash
```

You can also add the last line to your `~/.bashrc`.

---

### File Replacements (included in this repo)

Before launching the simulation, copy the following **custom files** from the `custom_tiago_files/` folder in this repository into your `tiago_public_ws`. These files should **replace or add to** the existing content, but **do not delete or overwrite unrelated files**.

1. Replace the launch file:

   * **Target path:** `./tiago_public_ws/src/tiago_simulation/tiago_gazebo/launch/tiago_gazebo.launch.py`

2. Replace or add the world files:

   * **Target path:** `./tiago_public_ws/src/pal_gazebo_worlds/worlds/`
   * Copy the files from `custom_tiago_files/worlds/` into this folder. Replace existing files only if they match in name.

3. Replace or add the model files:

   * **Target path:** `./tiago_public_ws/src/pal_gazebo_worlds/models/`
   * Copy the contents from `custom_tiago_files/models/` into this folder. Preserve existing models; only overwrite if a model with the same name already exists.

These files include the environment for pick-and-place, ArUco markers, and custom objects.

After copying the files, rebuild the workspace:

```bash
colcon build --symlink-install
source ./tiago_public_ws/install/setup.bash
```

---

### Launching the Simulation

To launch the TIAGo robot in Gazebo:

```bash
ros2 launch tiago_gazebo tiago_gazebo.launch.py is_public_sim:=True
```

---

### Running Task 1: Head Scan and ArUco Detection

To start the full perception pipeline:

```bash
ros2 launch tiago_head_scan head_scan.launch.py
```
To start task 2
```bash
ros2 launch tiago_pick_place pick_place.launch.py
```
