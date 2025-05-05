#!/bin/bash

# =============================================================
# TIAGo Simulation File Setup Script
# Run this script from the Tiago-Sim-Framework/ directory
# It copies custom launch, world, and model files into the workspace
# =============================================================

# Define source and target paths
SRC_DIR="$(pwd)/custom_tiago_files"         # Path to custom files (launch, models, worlds)
TARGET_WS="$(pwd)/tiago_public_ws"          # Path to your ROS 2 workspace

# === 1. Replace the launch file ===
echo "Copying custom launch file..."
cp -v "$SRC_DIR/launch/tiago_gazebo.launch.py" \
      "$TARGET_WS/src/tiago_simulation/tiago_gazebo/launch/"

# === 2. Add or overwrite world files ===
WORLD_SRC="$SRC_DIR/worlds"
WORLD_DST="$TARGET_WS/src/pal_gazebo_worlds/worlds"

echo "Copying world files..."
for file in "$WORLD_SRC"/*; do
    filename=$(basename "$file")
    cp -v "$file" "$WORLD_DST/$filename"    # Only overwrites files with the same name
done

# === 3. Add or overwrite model folders ===
MODELS_SRC="$SRC_DIR/models"
MODELS_DST="$TARGET_WS/src/pal_gazebo_worlds/models"

echo "Copying model files..."
for item in "$MODELS_SRC"/*; do
    name=$(basename "$item")
    if [ -d "$item" ]; then
        cp -vr "$item" "$MODELS_DST/"       # Copy full model directories
    else
        cp -v "$item" "$MODELS_DST/"        # Copy loose model files if any
    fi
done

# === 4. Build the workspace and source the environment ===
echo "Rebuilding the workspace..."
cd "$TARGET_WS"
colcon build --symlink-install

echo "Sourcing the environment..."
source "$TARGET_WS/install/setup.bash"

echo "File copy and build completed successfully."

