// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from tiago_custom_interfaces:srv/ExecutePickPlaceTask.idl
// generated code does not contain a copyright notice

#ifndef TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__EXECUTE_PICK_PLACE_TASK__STRUCT_H_
#define TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__EXECUTE_PICK_PLACE_TASK__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'object_name'
#include "rosidl_runtime_c/string.h"
// Member 'pick_pose'
// Member 'place_pose'
#include "geometry_msgs/msg/detail/pose_stamped__struct.h"

/// Struct defined in srv/ExecutePickPlaceTask in the package tiago_custom_interfaces.
typedef struct tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request
{
  /// nome oggetto, es. "cocacola" o "pringles"
  rosidl_runtime_c__String object_name;
  /// posizione oggetto
  geometry_msgs__msg__PoseStamped pick_pose;
  /// posizione destinazione
  geometry_msgs__msg__PoseStamped place_pose;
} tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request;

// Struct for a sequence of tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request.
typedef struct tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__Sequence
{
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in srv/ExecutePickPlaceTask in the package tiago_custom_interfaces.
typedef struct tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response
{
  bool success;
  rosidl_runtime_c__String message;
} tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response;

// Struct for a sequence of tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response.
typedef struct tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__Sequence
{
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__EXECUTE_PICK_PLACE_TASK__STRUCT_H_
