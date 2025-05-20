// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from tiago_custom_interfaces:srv/MoveTo.idl
// generated code does not contain a copyright notice

#ifndef TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__STRUCT_H_
#define TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'q_start'
#include "rosidl_runtime_c/primitives_sequence.h"
// Member 'goal'
#include "geometry_msgs/msg/detail/pose_stamped__struct.h"

/// Struct defined in srv/MoveTo in the package tiago_custom_interfaces.
typedef struct tiago_custom_interfaces__srv__MoveTo_Request
{
  rosidl_runtime_c__double__Sequence q_start;
  geometry_msgs__msg__PoseStamped goal;
} tiago_custom_interfaces__srv__MoveTo_Request;

// Struct for a sequence of tiago_custom_interfaces__srv__MoveTo_Request.
typedef struct tiago_custom_interfaces__srv__MoveTo_Request__Sequence
{
  tiago_custom_interfaces__srv__MoveTo_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} tiago_custom_interfaces__srv__MoveTo_Request__Sequence;


// Constants defined in the message

/// Struct defined in srv/MoveTo in the package tiago_custom_interfaces.
typedef struct tiago_custom_interfaces__srv__MoveTo_Response
{
  bool success;
} tiago_custom_interfaces__srv__MoveTo_Response;

// Struct for a sequence of tiago_custom_interfaces__srv__MoveTo_Response.
typedef struct tiago_custom_interfaces__srv__MoveTo_Response__Sequence
{
  tiago_custom_interfaces__srv__MoveTo_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} tiago_custom_interfaces__srv__MoveTo_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__STRUCT_H_
