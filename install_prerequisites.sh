#!/bin/bash

# =============================================================
# install_prerequisites.sh
# Installs required system packages for setting up the TIAGo simulation workspace
# Usage:
#   chmod +x install_prerequisites.sh
#   ./install_prerequisites.sh
# =============================================================

set -e  # Exit immediately if a command fails

echo "Updating package list..."
sudo apt-get update

echo "Installing required packages..."
sudo apt-get install -y \
    git \
    python3-vcstool \
    python3-rosdep \
    python3-colcon-common-extensions

echo "Prerequisites successfully installed."

# Note:
# If this is the first time setting up rosdep on this machine,
# you should run the following command manually:
#   sudo rosdep init && rosdep update
