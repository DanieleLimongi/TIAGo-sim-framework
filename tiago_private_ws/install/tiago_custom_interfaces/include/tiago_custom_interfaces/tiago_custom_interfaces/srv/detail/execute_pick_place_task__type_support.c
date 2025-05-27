// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from tiago_custom_interfaces:srv/ExecutePickPlaceTask.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "tiago_custom_interfaces/srv/detail/execute_pick_place_task__rosidl_typesupport_introspection_c.h"
#include "tiago_custom_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "tiago_custom_interfaces/srv/detail/execute_pick_place_task__functions.h"
#include "tiago_custom_interfaces/srv/detail/execute_pick_place_task__struct.h"


// Include directives for member types
// Member `object_name`
#include "rosidl_runtime_c/string_functions.h"
// Member `pick_pose`
// Member `place_pose`
#include "geometry_msgs/msg/pose_stamped.h"
// Member `pick_pose`
// Member `place_pose`
#include "geometry_msgs/msg/detail/pose_stamped__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__init(message_memory);
}

void tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_fini_function(void * message_memory)
{
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_member_array[3] = {
  {
    "object_name",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request, object_name),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "pick_pose",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request, pick_pose),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "place_pose",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request, place_pose),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_members = {
  "tiago_custom_interfaces__srv",  // message namespace
  "ExecutePickPlaceTask_Request",  // message name
  3,  // number of fields
  sizeof(tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request),
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_member_array,  // message members
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_type_support_handle = {
  0,
  &tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_tiago_custom_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, tiago_custom_interfaces, srv, ExecutePickPlaceTask_Request)() {
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, PoseStamped)();
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_member_array[2].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, PoseStamped)();
  if (!tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_type_support_handle.typesupport_identifier) {
    tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &tiago_custom_interfaces__srv__ExecutePickPlaceTask_Request__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "tiago_custom_interfaces/srv/detail/execute_pick_place_task__rosidl_typesupport_introspection_c.h"
// already included above
// #include "tiago_custom_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "tiago_custom_interfaces/srv/detail/execute_pick_place_task__functions.h"
// already included above
// #include "tiago_custom_interfaces/srv/detail/execute_pick_place_task__struct.h"


// Include directives for member types
// Member `message`
// already included above
// #include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__init(message_memory);
}

void tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_fini_function(void * message_memory)
{
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_message_member_array[2] = {
  {
    "success",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response, success),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "message",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response, message),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_message_members = {
  "tiago_custom_interfaces__srv",  // message namespace
  "ExecutePickPlaceTask_Response",  // message name
  2,  // number of fields
  sizeof(tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response),
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_message_member_array,  // message members
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_message_type_support_handle = {
  0,
  &tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_tiago_custom_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, tiago_custom_interfaces, srv, ExecutePickPlaceTask_Response)() {
  if (!tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_message_type_support_handle.typesupport_identifier) {
    tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &tiago_custom_interfaces__srv__ExecutePickPlaceTask_Response__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "tiago_custom_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "tiago_custom_interfaces/srv/detail/execute_pick_place_task__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers tiago_custom_interfaces__srv__detail__execute_pick_place_task__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_service_members = {
  "tiago_custom_interfaces__srv",  // service namespace
  "ExecutePickPlaceTask",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // tiago_custom_interfaces__srv__detail__execute_pick_place_task__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Request_message_type_support_handle,
  NULL  // response message
  // tiago_custom_interfaces__srv__detail__execute_pick_place_task__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_Response_message_type_support_handle
};

static rosidl_service_type_support_t tiago_custom_interfaces__srv__detail__execute_pick_place_task__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_service_type_support_handle = {
  0,
  &tiago_custom_interfaces__srv__detail__execute_pick_place_task__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, tiago_custom_interfaces, srv, ExecutePickPlaceTask_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, tiago_custom_interfaces, srv, ExecutePickPlaceTask_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_tiago_custom_interfaces
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, tiago_custom_interfaces, srv, ExecutePickPlaceTask)() {
  if (!tiago_custom_interfaces__srv__detail__execute_pick_place_task__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_service_type_support_handle.typesupport_identifier) {
    tiago_custom_interfaces__srv__detail__execute_pick_place_task__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)tiago_custom_interfaces__srv__detail__execute_pick_place_task__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, tiago_custom_interfaces, srv, ExecutePickPlaceTask_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, tiago_custom_interfaces, srv, ExecutePickPlaceTask_Response)()->data;
  }

  return &tiago_custom_interfaces__srv__detail__execute_pick_place_task__rosidl_typesupport_introspection_c__ExecutePickPlaceTask_service_type_support_handle;
}
