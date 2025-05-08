#!/bin/bash

# =============================================================
# TIAGo Simulation File Overwrite Script
# Run this script from the Tiago_Sim_Framework/ directory
# It copies custom launch, world, and model files into the workspace
# =============================================================

# Set the root directory (should be Tiago_Sim_Framework)
ROOT_DIR=$(pwd)

# Define source and target directories
CUSTOM_DIR="$ROOT_DIR/custom_tiago_files"
TARGET_LAUNCH="$ROOT_DIR/tiago_public_ws/src/tiago_simulation/tiago_gazebo/launch"
TARGET_WORLDS="$ROOT_DIR/tiago_public_ws/src/pal_gazebo_worlds/worlds"
TARGET_MODELS="$ROOT_DIR/tiago_public_ws/src/pal_gazebo_worlds/models"

# Function to copy files with overwrite behavior
copy_files() {
  local source_folder="$1"
  local target_folder="$2"

  echo "➤ Copying from $source_folder to $target_folder..."

  if [[ ! -d "$source_folder" ]]; then
    echo "Source folder not found: $source_folder"
    return
  fi

  mkdir -p "$target_folder"  # Create target if it doesn't exist
  cp -r "$source_folder"/* "$target_folder"/

  echo "Copy completed: $(basename "$source_folder")"
}

# Perform copies for each category
copy_files "$CUSTOM_DIR/launch" "$TARGET_LAUNCH"
copy_files "$CUSTOM_DIR/worlds" "$TARGET_WORLDS"
copy_files "$CUSTOM_DIR/models" "$TARGET_MODELS"

cd "$ROOT_DIR/tiago_public_ws"
# Build the workspace
colcon build

echo "All files have been copied successfully."
