#!/bin/bash
# =============================================================
# TIAGo Workspace Setup Script for ROS 2 Humble
# Make sure to run this script from the base directory where you want to create the workspace
# =============================================================

# 1. Create the workspace structure
mkdir -p ./tiago_public_ws/src        # Create the workspace and its 'src' subfolder
cd ./tiago_public_ws                  # Enter the workspace

# 2. Import required repositories from PAL Robotics
vcs import --input https://raw.githubusercontent.com/pal-robotics/tiago_tutorials/humble-devel/tiago_public.repos src

# 3. Initialize and update rosdep (needed once per machine)
sudo rosdep init                      # Initialize rosdep (skip if already done)
rosdep update                         # Update rosdep package index

# 4. Install dependencies for the packages in the workspace
rosdep install --from-paths src -y --ignore-src

# 5. Source the ROS 2 Humble environment
source /opt/ros/humble/setup.bash    # Load ROS 2 environment

# 6. Go back to the base directory before building
cd ../                               

# 7. Build the workspace with symlink install (useful for development)
colcon build --symlink-install

# 8. Source the built workspace to overlay the environment
source ./tiago_public_ws/install/setup.bash

# Tip:
# To avoid sourcing every time you open a terminal,
# you can add the following line to your ~/.bashrc:
# echo 'source ~/your/path/to/tiago_public_ws/install/setup.bash' >> ~/.bashrc

